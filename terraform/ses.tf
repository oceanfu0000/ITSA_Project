# SES Email Identity
resource "aws_ses_email_identity" "sender_email" {
  email = "kstay.2023@scis.smu.edu.sg"
}

# IAM Policy for EC2 to use SES
resource "aws_iam_role_policy" "ses_sns_policy" {
  name = "ses-sns-policy"
  role = aws_iam_role.ec2_crm_role.id  # Using the existing EC2 role

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "ses:SendEmail",
          "ses:SendRawEmail"
        ]
        Resource = "*"
      }
    ]
  })
}