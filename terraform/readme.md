# Terraform files

## [provider.tf](./provider.tf)
Defines the provider (aws) for terraform to use.
- Referenced by all other Terraform files to interact with AWS services.

## [aurora.tf](./aurora.tf)
Defines resources for setting up an Aurora database cluster, including subnets, security groups, and the database cluster itself.
- Depends on `vpc.tf` for VPC and subnet definitions.

## [backend.tf](./backend.tf)
Configures the backend for storing Terraform state in an S3 bucket.
- Independent but essential for state management.

## [cloudfront.tf](./cloudfront.tf)
Defines the CloudFront distribution for serving the S3-hosted website.
- Depends on `web-s3.tf` for the S3 bucket configuration.

## [sftp-ec2.tf](./sftp-ec2.tf)
Provisions an EC2 instance for SFTP and its associated security group.
- Depends on `vpc.tf` for VPC and subnet definitions.

## [terraform.tfvars](./terraform.tfvars)
Contains variable values for the Terraform configuration (not included in version control).
- Referenced by all other Terraform files to provide variable values.

## [variables.tf](./variables.tf)
Defines variables used in the Terraform configuration.
- Referenced by all other Terraform files to define variable types and default values.

## [vpc.tf](./vpc.tf)
Defines the VPC and subnets for the infrastructure.
- Referenced by `aurora.tf`, `sftp-ec2.tf`, and other files that require VPC and subnet information.

## [web-s3.tf](./web-s3.tf)
Defines the S3 bucket for hosting the web application.
- Referenced by `cloudfront.tf` for the CloudFront distribution configuration.

## [alb.tf](./alb.tf)
Defines the Application Load Balancer and related resources.
- Depends on `vpc.tf` for network configuration
- Depends on `cognito.tf` for authentication
- Depends on `crm-ec2.tf` for target instance

## [cognito.tf](./cognito.tf)
Defines Cognito User Pool and related resources for authentication.
- Referenced by `alb.tf` for authentication configuration

## [crm-ec2.tf](./crm-ec2.tf)
Provisions an EC2 instance for the CRM application and its associated security group.
- Depends on `vpc.tf` for VPC and subnet definitions
- Referenced by `alb.tf` for target group configuration

## [route53.tf](./route53.tf)
Configures Route 53 to route the domain to the ALB.
- Depends on `alb.tf` for the ALB configuration

# To Do:
- cognito.tf
  - [x] Ensure that the callback method (code flow/implicit flow) which is currently code flow is valid for alb to consume
- alb.tf
  - [x] figure out how to automatically consume cognito callback
  - [ ] Change subnet to crm-ec2 subnet
- crm-ec2.tf
  - [x] Configure git pull from priv repo
  - [ ] Change subnet to crm-ec2 subnet
- variables.tf
  - [x] Figure out how to get said variables
- vpc.tf
  - [ ] Add subnet for crm-ec2
- client-document-s3.tf
  - [ ] Create S3 bucket for client documents
- ses.tf
  - [ ] Create SES email service for sending emails
- sqs.tf
  - [ ] Create SQS service
- tran-ec2.tf
  - [ ] Create EC2 instance for the Transaction service
- dynamo.tf
  - [ ] Create DynamoDB table for transaction data
# Guides Followed:

### Setting up API-Gateway with Cognito
[guide](https://spacelift.io/blog/terraform-api-gateway)
Might not want to use API-Gateway

### Terraform for EC2 + github actions to deploy flask app
[guide](https://maryjonah.hashnode.dev/how-to-use-terraform-github-actions-to-deploy-a-flask-app)

### Linking ALB to EC2 target group
[guide](https://spacelift.io/blog/terraform-alb)

### How to get ec2 to pull from a private repo
[guide](https://stackoverflow.com/questions/71969910/clone-private-git-repo-inside-ec2-instance-with-terraform)

### Creating Terraform and CI/CD pipeline for CloudFront and S3 bucket to serve vue website
[based off this guide](https://medium.com/better-programming/deploy-a-cost-effective-vue-js-web-app-on-aws-with-terraform-and-github-actions-f84fb8df6d17)
