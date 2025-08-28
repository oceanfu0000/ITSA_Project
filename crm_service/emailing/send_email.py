from datetime import datetime
import boto3
import json
import uuid
from dataaccess.log_dao import add_audit_log
from dataaccess.models.models import AuditLog
from flask import g


def publish_email_request(recipient_email, title, body, client_uuid):
    """
    Publishes an email request to the SQS queue
    
    Args:
        recipient_email (str): Email address of the recipient
        title (str): Subject line of the email
        body (str): Body content of the email
        
    Returns:
        bool: True if message was published successfully, False otherwise
    """
    try:
        # Initialize SQS client
        sqs = boto3.client('sqs', region_name='ap-southeast-1')
        
        # Queue URL - make sure this matches your SQS queue
        QUEUE_URL = 'https://sqs.ap-southeast-1.amazonaws.com/148484133023/email-inbound-queue'
        
        #log here and get back the log lol
        log_data = AuditLog(
            action_by_user_uuid=uuid.UUID(g.user_id.replace("-", "")).bytes,
            action_to_uuid = uuid.UUID(client_uuid.replace("-", "")).bytes,
            log_type="EMAIL",
            date_time=datetime.now(),
            before_value = "Sending",
            #the log message is the email body,title, and recipient email
            log_message = f"Sending email to {recipient_email} with title '{title}' and body '{body}'",
        )
        res = add_audit_log(log_data)
        logid = res['log_id'] if res['success'] else None
        # Create message payload
        message = {
            "recipientEmail": recipient_email,
            "title": title,
            "body": body,
            "logID": str(logid)
        }
        
        # Send message to SQS
        response = sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageBody=json.dumps(message)  # Convert dict to JSON string
        )
        
        # Check if message was sent successfully
        if response['ResponseMetadata']['HTTPStatusCode'] == 200:
            print(f"Message sent successfully. MessageId: {response['MessageId']}")
            print(f"LogID for tracking: {message['logID']}")
            return True
        else:
            print("Failed to send message")
            return False
            
    except Exception as e:
        print(f"Error publishing message: {e}")
        return False

# Example usage
# if __name__ == '__main__':
#     # Example of how to use the function
#     publish_email_request(
#         recipient_email="kstay.2023@scis.smu.edu.sg",
#         title="Test Email",
#         body="This is a test email sent via SQS queue."
#     ) 