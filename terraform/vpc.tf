# Creates a VPC with a /16 CIDR block (large enough for many subnets)
resource "aws_vpc" "main" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_support   = true
  enable_dns_hostnames = true
}

# Create an Internet Gateway to allow internet access
resource "aws_internet_gateway" "igw" {
  vpc_id = aws_vpc.main.id
}

# Create a Route Table for Public Subnets to route traffic to the Internet Gateway
resource "aws_route_table" "public_rt" {
  vpc_id = aws_vpc.main.id

  route {
    cidr_block = "0.0.0.0/0"                 # Default route for all outbound internet traffic
    gateway_id = aws_internet_gateway.igw.id # Attach route to the IGW
  }
}

# Associate Public Subnet 1 with the Public Route Table
resource "aws_route_table_association" "public_1_assoc" {
  subnet_id      = aws_subnet.subnet_aurora_public_1.id
  route_table_id = aws_route_table.public_rt.id
}

# Associate Public Subnet 2 with the Public Route Table
resource "aws_route_table_association" "public_2_assoc" {
  subnet_id      = aws_subnet.subnet_aurora_public_2.id
  route_table_id = aws_route_table.public_rt.id
}

# Create Public Subnet 1 in the first availability zone for aurora db
resource "aws_subnet" "subnet_aurora_public_1" {
  vpc_id                  = aws_vpc.main.id
  cidr_block              = "10.0.1.0/24"           # /24 allows for 256 IPs
  availability_zone       = var.availability_zone_a # Use a variable to define the AZ
  map_public_ip_on_launch = true                    # Ensures instances get a public IP by default
}

# Create Public Subnet 2 in the second availability zone for aurora db
resource "aws_subnet" "subnet_aurora_public_2" {
  vpc_id            = aws_vpc.main.id
  cidr_block        = "10.0.2.0/24"
  availability_zone = var.availability_zone_b # Use a different AZ for high availability
}