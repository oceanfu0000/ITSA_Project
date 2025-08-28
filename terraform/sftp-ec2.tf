# Security Group for SFTP EC2
resource "aws_security_group" "sftp_sg" {
  name        = "sftp-security-group"
  description = "Security group for SFTP server"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"] # Consider restricting this to specific IP ranges
    description = "Allow SFTP access"
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
    description = "Allow all outbound traffic"
  }

  tags = {
    Name = "sftp-security-group"
  }
}

resource "aws_security_group" "sftp_client_sg" {
  name        = "sftp-client-security-group"
  description = "Security group for SFTP client"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
    description = "Allow SFTP access"
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
    description = "Allow all outbound traffic"
  }

  tags = {
    Name = "sftp-client-security-group"
  }
}

# Elastic IP for SFTP Server
resource "aws_eip" "sftp_eip" {
  tags = {
    Name = "sftp-elastic-ip"
  }
}

# Associate EIP with EC2 Instance
resource "aws_eip_association" "sftp_eip_assoc" {
  instance_id   = aws_instance.sftp_server.id
  allocation_id = aws_eip.sftp_eip.id
}

# EC2 Instance for SFTP
resource "aws_instance" "sftp_server" {
  ami           = "ami-078c1149d8ad719a7" # Ubuntu 22.04 LTS AMI for ap-southeast-1
  instance_type = "t2.nano"               # Smallest instance size for cost optimization
  key_name      = "cs301-g1t3"

  vpc_security_group_ids = [aws_security_group.sftp_sg.id]

  # Enable detailed monitoring for better usage tracking
  monitoring = true

  # Add credit specification for T2 instance
  credit_specification {
    cpu_credits = "standard" # Use standard credits to avoid unexpected costs
  }

  user_data = <<-EOF
              #!/bin/bash
              # Install openSSH server
              sudo apt update -y
              sudo apt install -y openssh-server
              sudo systemctl start ssh
              sudo systemctl enable ssh
              EOF

  tags = {
    Name = "sftp-server"
  }
}

# Data source to fetch the secret from AWS Secrets Manager
data "aws_secretsmanager_secret_version" "pem_key" {
  secret_id = "ec2/cs301-g1t3"
}