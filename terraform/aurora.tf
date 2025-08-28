# Create an Aurora Subnet Group with the two public subnets
resource "aws_db_subnet_group" "aurora" {
  name       = "aurora-subnet-group"
  subnet_ids = [aws_subnet.subnet_aurora_public_1.id, aws_subnet.subnet_aurora_public_2.id]
}

# Create a Security Group to allow database access
resource "aws_security_group" "aurora_sg" {
  vpc_id = aws_vpc.main.id

  ingress {
    from_port   = 3306 # Allow MySQL/Aurora traffic
    to_port     = 3306
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"] # ⚠️ Allows open access (not secure, restrict to specific IPs)
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"] # Allow outbound traffic to anywhere
  }
}

# Create the Aurora Cluster
resource "aws_rds_cluster" "aurora" {
  cluster_identifier     = "aurora-cluster"
  engine                 = "aurora-mysql"            # Use Aurora with MySQL engine
  engine_version         = "8.0.mysql_aurora.3.04.0" # Aurora MySQL version
  database_name          = "mydatabase"              # Default database name
  master_username        = "admin"                   # Database admin username
  master_password        = "dahai&kevin"             # ⚠️ Hardcoded password (Use AWS Secrets Manager instead!)
  db_subnet_group_name   = aws_db_subnet_group.aurora.name
  vpc_security_group_ids = [aws_security_group.aurora_sg.id]
  skip_final_snapshot    = true # Skip snapshot when deleting (useful for testing)
}

# Create a single Aurora instance within the cluster
resource "aws_rds_cluster_instance" "aurora_instance" {
  identifier          = "aurora-instance-1"
  cluster_identifier  = aws_rds_cluster.aurora.id
  instance_class      = "db.t3.medium" # Small instance for cost savings (not production-ready)
  engine              = aws_rds_cluster.aurora.engine
  publicly_accessible = true # ✅ Make it publicly accessible
}

# Output the Aurora Cluster endpoint
output "aurora_endpoint" {
  value = aws_rds_cluster.aurora.endpoint
}