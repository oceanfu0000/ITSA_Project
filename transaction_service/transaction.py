from flask import Flask, jsonify, request, send_file
import boto3
from flask_cors import CORS
from decimal import Decimal
from datetime import datetime
import paramiko
import os
from botocore.exceptions import ClientError
from flask_apscheduler import APScheduler
import json

app = Flask(__name__)
CORS(app)
scheduler = APScheduler()

# Initialize DynamoDB client
dynamodb = boto3.resource('dynamodb', region_name='ap-southeast-1')
table = dynamodb.Table('transaction-table')

# Scheduler configuration
class Config:
    SCHEDULER_API_ENABLED = True
    SCHEDULER_TIMEZONE = "Asia/Singapore"

app.config.from_object(Config())

# Health check endpoint
@app.route('/transact-api/v1/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

# Register the scheduled job
@scheduler.task('interval', id='update_transactions', minutes=1, misfire_grace_time=900)
def scheduled_job():
    """Wrapper for the scheduled task"""
    print(f"Starting scheduled update at {datetime.now()}")
    scheduled_update()

# Get transactions for a specific user
@app.route('/transact-api/v1/get/<account_uuid>', methods=['GET'])
def get_user_transactions(account_uuid):
    try:
        response = table.query(
            KeyConditionExpression='account_uuid = :account_uuid',
            ExpressionAttributeValues={
                ':account_uuid': account_uuid
            }
        )
        return jsonify(response['Items']), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
@app.route('/transact-api/v1/get-all', methods=['GET'])
def get_all_transactions():
    try:
        response = table.scan()
        items = response['Items']
        
        # Account for pagination
        while 'LastEvaluatedKey' in response:
            response = table.scan(ExclusiveStartKey=response['LastEvaluatedKey'])
            items.extend(response['Items'])

        return jsonify(items), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Scheduler functions
def get_secret():
    secret_name = "ec2/cs301-g1t3"
    region_name = "ap-southeast-1"

    # Create a Secrets Manager client
    session = boto3.session.Session()
    client = session.client(
        service_name='secretsmanager',
        region_name=region_name
    )

    try:
        get_secret_value_response = client.get_secret_value(
            SecretId=secret_name
        )
    except ClientError as e:
        raise e

    secret = get_secret_value_response['SecretString']
    return secret

def scheduled_update():
    """Function to be scheduled - downloads file and updates DynamoDB"""
    try:
        # First get the file from SFTP
        local_file = sftp_transfer()
        if not local_file:
            return

        # Read and parse the transactions
        with open(local_file, 'r') as f:
            transactions = json.load(f)

        # Process each transaction and update DynamoDB
        for transaction in transactions:
            item = {
                'account_uuid': transaction['account_uuid'],
                'transaction_id': transaction['transaction_id'],
                'transaction_type': transaction['transaction_type'],
                'amount': Decimal(str(transaction.get('amount', 0.0))), 
                'date': transaction['date'],
                'status': transaction['status']
            }
            
            table.put_item(Item=item)

        print(f"Scheduled update completed successfully at {datetime.now()}")
    except Exception as e:
        print(f"Error in scheduled update: {str(e)}")

def sftp_transfer():
    # SFTP Server Details
    sftp_host = "52.74.58.198" 
    sftp_port = 22
    
    # Retrieve the secret
    secret = get_secret()

    sftp_user = "ubuntu"
    key_file_path = "/tmp/temp_key.pem"

    # Check if key file exists, if not create it
    if not os.path.exists(key_file_path):
        print("Creating new key file...")
        # Write the private key to a temporary file
        with open(key_file_path, "w") as key_file:
            key_file.write(secret)
        
        # Set the correct permissions for the key file
        os.chmod(key_file_path, 0o400)
    else:
        print("Using existing key file...")

    # Files to transfer
    remote_file = "/home/ubuntu/transactions.json"
    local_file = "/tmp/transactions.json"
    
    try:
        # Initialize SSH client
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())  # Automatically add unknown host keys
        
        # Load private key for authentication
        private_key = paramiko.RSAKey.from_private_key_file(key_file_path)

        print(f"Attempting to connect to SFTP server at {sftp_host}:{sftp_port}...")
        # Connect to the SFTP server using the private key with timeout
        ssh.connect(
            hostname=sftp_host,
            port=sftp_port,
            username=sftp_user,
            pkey=private_key,
            timeout=30,  # 30 second timeout
            banner_timeout=30  # 30 second banner timeout
        )

        print("Connected to the SFTP server")
        # Start an SFTP session
        sftp = ssh.open_sftp()

        # Check if remote file exists if not end the function
        try:
            sftp.stat(remote_file)
            print("Remote file exists, proceeding with download...")
        except FileNotFoundError:
            print("Remote file does not exist, waiting for next watch...")
            sftp.close()
            ssh.close()
            return None

        print("Downloading the file...")
        sftp.get(remote_file, local_file)

        # Find the current date and time
        current_date_time = datetime.now().strftime("%d-%m-%Y_%H-%M-%S")

        # Rename the remote file to old_transactions.json
        sftp.rename(remote_file, f"/home/ubuntu/old_transactions_{current_date_time}.json")
        
        print(f"File successfully downloaded to {local_file}")

        # Close the SFTP session and SSH connection
        sftp.close()
        ssh.close()

        # Return file to client to pass to the next function
        return local_file

    except paramiko.SSHException as e:
        print(f"SSH Connection Error: {str(e)}")
        print("Please verify the server is running and accessible")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {str(e)}")
        return None

if __name__ == "__main__":
    scheduler.init_app(app)
    scheduler.start()
    app.run(host="0.0.0.0", port=80, debug=True)
