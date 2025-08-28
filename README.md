# Project Setup and Testing Guide

This document provides instructions for both testing the current setup and setting up the project in a new region.

## 1. Testing Current Setup

### Application URLs
- Frontend Application: [Your CloudFront URL](www.itsag1t3.com)

### Login Credentials
```
AGENT
email: joelyn.chua.2023@scis.smu.edu.sg
password: Joelyn123!

ADMIN
email: htknyx@gmail.com
password: Hnin123!

ROOT
email: kainoahowj@gmail.com
password: Bacon1111!!!!
second password: root
```

### Testing Steps
1. Access the frontend application through the [CloudFront URL](www.itsag1t3.com)
2. Log in using the test credentials
3. Navigate through the following test scenarios:
   - Create a new customer
   - View transaction history
   - Generate reports

## 2. New Region Setup 

### Prerequisites
- AWS CLI configured with appropriate credentials
- Terraform installed (version >= 1.0.0)
- Node.js (version >= 14.x)
- Python 3.8 or higher

### Infrastructure Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/cs301-itsa/project-2024-25t2-project-2024-25t2-g1-t3
   cd project-2024-25t2-project-2024-25t2-g1-t3
   ```

2. Configure AWS credentials:
   ```bash
   aws configure
   # Enter your AWS Access Key ID
   # Enter your AWS Secret Access Key
   # Enter your default region (e.g., ap-east-1 for Hong Kong)
   ```

3. Initialize and apply Terraform:
   ```bash
   cd terraform
   terraform init
   terraform plan
   terraform apply
   ```

### Service Configuration
1. CRM Service:
   ```bash
   cd crm_service
   npm install
   npm start
   ```

2. Transaction Service:
   ```bash
   cd transaction_service
   npm install
   npm start
   ```

3. Email Service:
   ```bash
   cd email_service
   npm install
   npm start
   ```

### Environment Variables
Create a `.env` file in each service directory with the following variables:
```
AWS_REGION=ap-southeast-1
COGNITO_USER_POOL_ID=[your-user-pool-id]
COGNITO_CLIENT_ID=[your-client-id]
API_GATEWAY_URL=[your-api-gateway-url]
DATABASE_URL=[your-aurora-db-url]
```

### Database Setup
1. Execute SQL scripts:
   ```bash
   cd sql
   psql -h [your-aurora-endpoint] -U [username] -d [database-name] -f setup.sql
   ```

### Frontend Setup
1. Configure the web application:
   ```bash
   cd webapp/cs301_proj
   npm install
   npm run build
   ```

2. Deploy to S3:
   ```bash
   aws s3 sync build/ s3://[your-bucket-name]
   ```
   OR
   
3. Use the configured github actions

## Troubleshooting

### Common Issues
1. AWS Credentials:
   - Ensure AWS credentials are properly configured
   - Verify IAM roles and permissions

2. Database Connection:
   - Check security group settings
   - Verify database credentials
   - Ensure proper VPC configuration

3. Service Communication:
   - Verify SQS queue configurations
   - Check SNS topic settings
   - Ensure proper IAM roles for service-to-service communication

### Support
For additional support or questions, please contact:
- Technical Support: [support-email]
- Project Maintainers: [maintainer-email]

## Security Notes
- Never commit AWS credentials or sensitive information
- Regularly rotate access keys and secrets
- Follow the principle of least privilege for IAM roles
- Enable encryption at rest for all data stores
- Implement proper network security groups and NACLs
