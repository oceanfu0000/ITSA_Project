# SNS Topic for email notifications
resource "aws_sns_topic" "email_notifications" {
  name = "email-notifications-topic"
}

# SNS Topic Policy to allow SES to publish
resource "aws_sns_topic_policy" "email_notifications_policy" {
  arn = aws_sns_topic.email_notifications.arn

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Principal = {
          Service = "ses.amazonaws.com"
        }
        Action   = "SNS:Publish"
        Resource = aws_sns_topic.email_notifications.arn
        Condition = {
          StringEquals = {
            "AWS:SourceAccount": data.aws_caller_identity.current.account_id
          }
        }
      }
    ]
  })
}

# SNS Topic Subscription to existing SQS Queue
resource "aws_sns_topic_subscription" "email_notifications_sqs_target" {
  topic_arn = aws_sns_topic.email_notifications.arn
  protocol  = "sqs"
  endpoint  = aws_sqs_queue.email_queue.arn
}

# IAM Policy for SNS to publish to SQS
resource "aws_iam_role_policy" "email_notifications_sqs_policy" {
  name = "email-notifications-sqs-policy"
  role = aws_iam_role.ec2_transactions_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "sns:Publish"
        ]
        Resource = aws_sns_topic.email_notifications.arn
      }
    ]
  })
}