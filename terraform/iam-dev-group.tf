// Create a new file: iam-developer-group.tf
resource "aws_iam_group" "developers" {
  name = "developers"
}

resource "aws_iam_group_policy" "developer_access" {
  name  = "developer_access"
  group = aws_iam_group.developers.name

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          # S3 actions
          "s3:*",
          # EC2 actions
          "ec2:Describe*",
          "ec2:Get*",
          # CloudWatch Logs
          "logs:*",
          # RDS/Aurora
          "rds:Describe*",
          "rds:List*",
          # DynamoDB
          "dynamodb:*",
          # SQS
          "sqs:*",
          # SNS
          "sns:*",
          # CloudFront
          "cloudfront:*",
          # Systems Manager for accessing EC2
          "ssm:StartSession",
          "ssm:DescribeSessions",
          "ssm:GetConnectionStatus",
          "ssm:DescribeInstanceProperties",
          "ssm:TerminateSession",
          # IAM read access
          "iam:Get*",
          "iam:List*"
        ]
        Resource = "*"
      }
    ]
  })
}

resource "aws_iam_group_membership" "developers" {
  name = "developer-group-membership"
  users = [
    "dahai",
    "kevin",
    "kaisheng",
    "hnin",
    "isaac",
    "joelyn",
    "kainoa"
  ]
  group = aws_iam_group.developers.name
}