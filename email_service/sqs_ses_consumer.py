import boto3
import json

# Initialize SQS client
sqs = boto3.client('sqs', region_name='ap-southeast-1')  # Change region if needed

# Set your queue URL
QUEUE_URL = 'https://sqs.ap-southeast-1.amazonaws.com/148484133023/email-inbound-queue'

def sendEmail(recipientEmail, title, body, logID):
    # SES send email here
    ses = boto3.client('ses', region_name='ap-southeast-1')
    response = ses.send_email(
        Source='kstay.2023@scis.smu.edu.sg',
        Destination={'ToAddresses': [recipientEmail]},
        Message={'Subject': {'Data': title}, 'Body': {'Text': {'Data': body}}},
        Tags=[{'Name': 'logID', 'Value': logID}],
        ConfigurationSetName='email-tracking'
    )
    
    # Check if email is sent successfully
    if response['ResponseMetadata']['HTTPStatusCode'] == 200:
        print(f"Email sent successfully to {recipientEmail}")
        return True
    else:
        print(f"Failed to send email to {recipientEmail}")
        return False

def poll_sqs():
    print("Polling SQS for messages...")
    while True:
        response = sqs.receive_message(
            QueueUrl=QUEUE_URL,
            MaxNumberOfMessages=10, 
            WaitTimeSeconds=10
        )

        messages = response.get('Messages', [])
        if not messages:
            print("No messages found.")
            continue

        for message in messages:
            try:
                # Parse the JSON string into a Python dictionary
                message_data = json.loads(message['Body'])
                
                # Now you can access the keys in the dictionary
                recipient_email = message_data['recipientEmail']
                logID = message_data['logID']
                title = message_data['title']
                body = message_data['body']

                isSent = sendEmail(recipient_email, title, body, logID)

                # Delete message after successful processing
                sqs.delete_message(
                    QueueUrl=QUEUE_URL,
                    ReceiptHandle=message['ReceiptHandle']
                    )
                print("Message deleted.")

            except json.JSONDecodeError as e:
                print(f"Failed to parse message body as JSON: {e}")
                sqs.delete_message(
                    QueueUrl=QUEUE_URL,
                    ReceiptHandle=message['ReceiptHandle']
                    )
                print("Message deleted.")
            except KeyError as e:
                print(f"Missing key in message data: {e}")
                sqs.delete_message(
                    QueueUrl=QUEUE_URL,
                    ReceiptHandle=message['ReceiptHandle']
                    )
                print("Message deleted.")
            except Exception as e:
                print(f"Failed to process message: {e}")
                sqs.delete_message(
                    QueueUrl=QUEUE_URL,
                    ReceiptHandle=message['ReceiptHandle']
                    )
                print("Message deleted.")

if __name__ == '__main__':
    try:
        poll_sqs()
    except KeyboardInterrupt:
        print("Stopping SQS consumer...")