resource "aws_sqs_queue" "email_queue" {
  name                      = "email-outbound-queue"
  delay_seconds             = 0
  max_message_size         = 262144  
  message_retention_seconds = 345600  
  receive_wait_time_seconds = 20      
  visibility_timeout_seconds = 60


  # Enable Server-Side Encryption
  sqs_managed_sse_enabled = true

}

# IAM Policy for the main queue
resource "aws_sqs_queue_policy" "email_queue_policy" {
  queue_url = aws_sqs_queue.email_queue.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Principal = {
          AWS = "*"  # You might want to restrict this to specific AWS accounts or IAM roles
        }
        Action = [
          "sqs:SendMessage",
          "sqs:ReceiveMessage",
          "sqs:DeleteMessage",
          "sqs:GetQueueAttributes"
        ]
        Resource = aws_sqs_queue.email_queue.arn
        Condition = {
          ArnLike = {
            "aws:SourceArn": "arn:aws:*:*:${data.aws_caller_identity.current.account_id}:*"
          }
        }
      },
      # Add permission for SNS to publish to SQS
      {
        Effect = "Allow"
        Principal = {
          Service = "sns.amazonaws.com"
        }
        Action = "sqs:SendMessage"
        Resource = aws_sqs_queue.email_queue.arn
        Condition = {
          ArnEquals = {
            "aws:SourceArn": aws_sns_topic.email_notifications.arn
          }
        }
      }
    ]
  })
}

# Get current AWS account ID
data "aws_caller_identity" "current" {}

# SQS Queue for email processing
resource "aws_sqs_queue" "email_processing_queue" {
  name                      = "email-inbound-queue"
  delay_seconds             = 0
  max_message_size         = 262144
  message_retention_seconds = 1209600  # 14 days (maximum allowed)
  receive_wait_time_seconds = 20
  visibility_timeout_seconds = 120     # 5 minutes for processing

  # Enable Server-Side Encryption
  sqs_managed_sse_enabled = true
}

# IAM Policy for the email processing queue
resource "aws_sqs_queue_policy" "email_processing_queue_policy" {
  queue_url = aws_sqs_queue.email_processing_queue.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Principal = {
          AWS = "*"
        }
        Action = [
          "sqs:SendMessage",
          "sqs:ReceiveMessage",
          "sqs:DeleteMessage",
          "sqs:GetQueueAttributes"
        ]
        Resource = aws_sqs_queue.email_processing_queue.arn
        Condition = {
          ArnLike = {
            "aws:SourceArn": "arn:aws:*:*:${data.aws_caller_identity.current.account_id}:*"
          }
        }
      }
    ]
  })
}