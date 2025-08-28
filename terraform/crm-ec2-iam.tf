resource "aws_iam_role" "ec2_crm_role" {
  name = "ec2-crm-role"

  assume_role_policy = <<EOF
                        {
                        "Version": "2012-10-17",
                        "Statement": [
                            {
                            "Action": "sts:AssumeRole",
                            "Principal": {
                                "Service": "ec2.amazonaws.com"
                            },
                            "Effect": "Allow",
                            "Sid": ""
                            }
                        ]
                        }
                        EOF

  tags = {
    tag-key = "tag-value"
  }
}

# Attach policies to the role (Exmaple below)
# resource "aws_iam_role_policy_attachment" "ec2_trasactions_role_policies_secrets" {
#   role       = aws_iam_role.ec2_trasactions_role.name
#   policy_arn = "arn:aws:iam::aws:policy/SecretsManagerReadWrite"
# }

# Attach S3 Policy
resource "aws_iam_role_policy_attachment" "ec2_s3_policy" {
  role       = aws_iam_role.ec2_crm_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonS3FullAccess"
}

# Attach Aurora Policy
resource "aws_iam_role_policy_attachment" "ec2_aurora_policy" {
  role       = aws_iam_role.ec2_crm_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonRDSDataFullAccess"
}

# Attach IAM profile
resource "aws_iam_instance_profile" "ec2_crm_profile" {
  name = "ec2_crm_profile"
  role = aws_iam_role.ec2_crm_role.name
}

# Attach SQS Policy
resource "aws_iam_role_policy_attachment" "ec2_sqs_policy" {
  role       = aws_iam_role.ec2_crm_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonSQSFullAccess"
}
