# Security Group for CRM EC2
resource "aws_security_group" "crm_sg" {
  name        = "crm-security-group"
  description = "Security group for CRM server"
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
    Name = "crm-security-group"
  }
}


# EC2 Instance for CRM
resource "aws_instance" "crm_server" {
  ami           = "ami-004a1c76ee8e91c7c" # Amazon Linux
  instance_type = "t3.micro"
  subnet_id     = aws_subnet.subnet_aurora_public_1.id
  key_name      = "cs301-g1t3"

  # Attach the IAM role to the EC2 instance
  iam_instance_profile = aws_iam_instance_profile.ec2_crm_profile.name

  vpc_security_group_ids = [aws_security_group.crm_sg.id]

  monitoring = true

  credit_specification {
    cpu_credits = "standard"
  }

  user_data = templatefile("${path.module}/crm_user_data.sh", {
    gh_token           = var.gh_token
    aurora_db_conn_str = var.aurora_db_conn_str
  })

  lifecycle {
    create_before_destroy = true
    prevent_destroy       = false
  }

  tags = {
    Name = "crm-server"
  }
}
