## Pure Monolithic Arci
![diagram](image.png)
## idk what this is but i think it makes sense
- Diagaram is missing KMS, CM and CW but it should be inside            

![alt diagram](image-1.png)

## Flows
### Agent logs into system
1. Agent connects to Route 53
2. Route 53 points to cloudfront CDN (acts as cache)
   1. S3 Bucket stores static webpage
3. Agent is prompted to login
   1. API call is made to AWS Cognito
   2. Session token is returned
4. Webapp makes API call to retrieve list of clients
5. API gateway authenticates request
6. API gateway forwards request to ALB
7. ALB forwards request to EC2 instance
8. EC2 instance fetches from RDS Proxy
   1. RDS proxy fetches from auroraDB
9. Returns JSON data to Webapp
10. Webapp displays list of clients

### Agent Creates a Client (assuming already logged in)
1. Webapp validates fields 
2. Webapp makes API call to create client
3. API gateway authenticates request
4. API gateway forwards request to ALB
5. ALB forwards request to EC2 instance
6. EC2 Instance processes the request
   1. Triggers the stored procedure function to create Client via RDS Proxy
   2. Sends request to Simple Email Service (SES) to send email
      1. SES publishes status of email to Simple Notification Service (SNS)
      2. Triggers Lambda function
      3. Lambda function updates RDS