resource "aws_iam_role" "ec2_transactions_role" {
  name = "ec2-transactions-role"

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

# Attach policies to the role
resource "aws_iam_role_policy_attachment" "ec2_transactions_role_policies_secrets" {
  role       = aws_iam_role.ec2_transactions_role.name
  policy_arn = "arn:aws:iam::aws:policy/SecretsManagerReadWrite"
}

resource "aws_iam_role_policy_attachment" "ec2_transactions_role_policies_dynamodb" {
  role       = aws_iam_role.ec2_transactions_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonDynamoDBFullAccess"
}

resource "aws_iam_instance_profile" "ec2_transactions_profile" {
  name = "ec2_transactions_profile"
  role = aws_iam_role.ec2_transactions_role.name
}
