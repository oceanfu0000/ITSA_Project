# Security Group for CRM EC2
resource "aws_security_group" "transact_sg" {
  name        = "transact-security-group"
  description = "Security group for Transaction server"
  vpc_id      = aws_vpc.main.id

  ingress {
    from_port       = 80
    to_port         = 80
    protocol        = "tcp"
    security_groups = [aws_security_group.alb_sg.id]
    description     = "Allow HTTP from ALB"
  }

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
    description = "Allow SSH from all IPs"
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
    description = "Allow all outbound traffic"
  }

  tags = {
    Name = "transact-security-group"
  }
}


# EC2 Instance for Transaction Service
resource "aws_instance" "transact_server" {
  ami           = "ami-0df7a207adb9748c7" # Amazon Linux 2023 AMI
  instance_type = "t2.micro"
  subnet_id     = aws_subnet.subnet_aurora_public_1.id
  key_name      = "cs301-g1t3"

  # Attach the IAM role to the EC2 instance
  iam_instance_profile = aws_iam_instance_profile.ec2_transactions_profile.name

  vpc_security_group_ids = [aws_security_group.transact_sg.id]

  monitoring = true

  credit_specification {
    cpu_credits = "standard"
  }

  user_data = templatefile("${path.module}/transact_user_data.sh", {
    gh_token = var.gh_token
  })

  lifecycle {
    create_before_destroy = true
    prevent_destroy       = false
  }

  tags = {
    Name = "transact-server"
  }
}
