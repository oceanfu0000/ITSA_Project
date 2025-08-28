import boto3
import json
import time
import os
import pymysql
from sqlalchemy import create_engine, Column, BIGINT, BINARY, TIMESTAMP, Text, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Register PyMySQL as the MySQL driver
pymysql.install_as_MySQLdb()

# Database connection using classic SQLAlchemy with PyMySQL
DATABASE_URL = os.getenv('DATABASE_URL')
if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is not set")

engine = create_engine(DATABASE_URL, pool_recycle=3600)
Session = sessionmaker(bind=engine)
Base = declarative_base()

# Define the AuditLog model using declarative base
class AuditLog(Base):
    __tablename__ = 'audit_log'
    
    log_id = Column(BIGINT, primary_key=True, server_default=text("'0'"))
    action_by_user_uuid = Column(BINARY(16))
    action_to_uuid = Column(BINARY(16))
    after_value = Column(Text)
    attribute_name = Column(Text)
    before_value = Column(Text)
    crud_action = Column(Text)
    action_table = Column(Text)
    API_path = Column(Text)
    log_type = Column(Text)
    date_time = Column(TIMESTAMP)
    log_message = Column(Text)

# Initialize the SQS client (make sure your AWS credentials are properly configured)
sqs = boto3.client('sqs', region_name='ap-southeast-1')  # Adjust region if needed

# Set your SQS queue URL
QUEUE_URL = 'https://sqs.ap-southeast-1.amazonaws.com/148484133023/email-outbound-queue'

def update_audit_log(logid, after_value):
    """Update the after_value of an existing AuditLog record."""
    session = Session()
    try:
        # Retrieve the AuditLog record using the primary key (log_id)
        log = session.get(AuditLog, logid)
        if not log:
            print(f"No AuditLog found with log_id: {logid}")
            return {"success": False, "message": f"No log found with log_id: {logid}"}
        log.after_value = after_value
        session.commit()
        return {"success": True, "message": "Audit log updated successfully", "log_id": log.log_id}
    except Exception as e:
        session.rollback()
        return {"success": False, "message": str(e)}
    finally:
        session.close()

def process_notification(notification):
    """Process an SES notification and update the audit log in the database."""
    try:
        # Extract notification type and mail info
        notification_type = notification.get("eventType", "Unknown")
        mail_info = notification.get("mail", {})

        # Extract the logID from the tags (if available)
        tags = mail_info.get("tags", {})
        log_id = tags.get("logID", [None])[0]  # Assuming tags is a dict with list values

        # Extract common headers (optional, for additional logging or debugging)
        common_headers = mail_info.get("commonHeaders", {})
        subject = common_headers.get("subject", "No Subject")
        
        # Process different types of notifications
        if notification_type == "Delivery":
            delivery_info = notification.get("delivery", {})
            status = "Delivered"
            recipients = delivery_info.get("recipients", [])
            timestamp = delivery_info.get("timestamp", "Unknown")
            message_id = mail_info.get("messageId", "Unknown")
            smtp_response = delivery_info.get("smtpResponse", "Unknown")
        elif notification_type == "Bounce":
            bounce_info = notification.get("bounce", {})
            status = "Bounced"
            recipients = [r.get("emailAddress", "") for r in bounce_info.get("bouncedRecipients", [])]
            timestamp = bounce_info.get("timestamp", "Unknown")
            message_id = mail_info.get("messageId", "Unknown")
            bounce_type = bounce_info.get("bounceType", "Unknown")
            bounce_subtype = bounce_info.get("bounceSubType", "Unknown")
        elif notification_type == "Complaint":
            complaint_info = notification.get("complaint", {})
            status = "Complaint"
            recipients = [r.get("emailAddress", "") for r in complaint_info.get("complainedRecipients", [])]
            timestamp = complaint_info.get("timestamp", "Unknown")
            message_id = mail_info.get("messageId", "Unknown")
            complaint_feedback_type = complaint_info.get("complaintFeedbackType", "Unknown")
        else:
            status = notification_type.upper()
            recipients = []
            timestamp = "Unknown"
            message_id = mail_info.get("messageId", "Unknown")
        
        # Update the corresponding audit log entry with the status
        result = update_audit_log(log_id, status)
        print(f"Status: {status}, Recipients: {recipients}, Timestamp: {timestamp}, LogID: {log_id}")
        return result
    except Exception as e:
        print(f"Failed to process notification: {e}")
        return {"success": False, "message": str(e)}

def poll_sqs():
    """Continuously poll SQS for messages and process them."""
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
                # Parse the SNS message wrapping the SES notification
                sns_message = json.loads(message['Body'])
                
                # Check if the SNS message contains a notification
                if sns_message.get("Type") == "Notification":
                    ses_notification = json.loads(sns_message.get("Message", "{}"))
                    
                    # Process the SES notification
                    status = process_notification(ses_notification)
                    print(f"Status: {status}")
                    
                    # Delete the message from the SQS queue after processing
                    sqs.delete_message(
                        QueueUrl=QUEUE_URL,
                        ReceiptHandle=message['ReceiptHandle']
                    )
                    print("Message deleted.")
                else:
                    print(f"Unexpected message type: {sns_message.get('Type')}")
                    # Delete messages that are not of type 'Notification'
                    sqs.delete_message(
                        QueueUrl=QUEUE_URL,
                        ReceiptHandle=message['ReceiptHandle']
                    )
                    print("Unexpected message deleted from queue.")
            except json.JSONDecodeError as e:
                print(f"Failed to parse message body as JSON: {e}")
                # Delete the message if it is not valid JSON
                sqs.delete_message(
                    QueueUrl=QUEUE_URL,
                    ReceiptHandle=message['ReceiptHandle']
                )
                print("Invalid JSON message deleted from queue.")
            except KeyError as e:
                print(f"Missing key in message data: {e}")
                # Delete the message if required keys are missing
                sqs.delete_message(
                    QueueUrl=QUEUE_URL,
                    ReceiptHandle=message['ReceiptHandle']
                )
                print("Message with missing keys deleted from queue.")
            except Exception as e:
                print(f"Failed to process message: {e}")
                # Delete message if some other error occurred
                sqs.delete_message(
                    QueueUrl=QUEUE_URL,
                    ReceiptHandle=message['ReceiptHandle']
                )
                print("Error message deleted from queue.")
        
        time.sleep(1)  # Short delay before next poll

if __name__ == '__main__':
    try:
        poll_sqs()
    except KeyboardInterrupt:
        print("Stopping SQS consumer...")
