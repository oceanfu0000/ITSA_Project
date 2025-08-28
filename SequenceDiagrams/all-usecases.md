## 1. Update Bank Account Transactions
### Main Flow
``` mermaid
sequenceDiagram

    participant Lambda as Scheduled Lambda Function
    participant ExternalSFTP as External SFTP Server
    participant S3SFTP as S3
    participant ALB as Application Load Balancer
    participant TMS as Transaction microservice
    participant DynamoDB as DynamoDB
    participant Backup as Secondary DynamoDB


    Lambda->>ExternalSFTP: Get Files
    ExternalSFTP->>S3SFTP: Get Files
    S3SFTP-->>ExternalSFTP: Files
    ExternalSFTP-->> Lambda: Files
    Lambda->>Lambda: Process Files
    Lambda->>ALB:POST Transactions
    ALB->>TMS:POST Transactions
    TMS->>DynamoDB:Write Transactions
    DynamoDB-)Backup: Replicate
    DynamoDB-->>TMS: Success
    TMS-->>ALB: Success
    ALB-->>Lambda:Success
```

### Alt Flow
``` mermaid
sequenceDiagram

    participant Lambda as Scheduled Lambda Function
    participant ExternalSFTP as External SFTP Server
    participant S3SFTP as S3
    participant ALB as Application Load Balancer
    participant TMS as Transaction microservice
    participant DynamoDB as DynamoDB
    participant Backup as Secondary DynamoDB


    Lambda->>ExternalSFTP: Get Files
    ExternalSFTP->>S3SFTP: Get Files
    S3SFTP-->>ExternalSFTP: Files
    ExternalSFTP-->> Lambda: Files
    Lambda->>Lambda: Process Files
    Lambda->>ALB:POST Transactions
    ALB->>TMS:POST Transactions
    TMS->>DynamoDB:Write Transactions
    DynamoDB-->>TMS: Failure
    TMS->>Backup:Write Transactions
    Backup-->>TMS:Success
    TMS-->>ALB: Success
    ALB-->>Lambda:Success
```

## 2. Secure Authentication with Cognito 
``` mermaid
sequenceDiagram
    participant ag as Agent(browser)
    participant WebApp as Web App (S3)
    participant Cognito
    participant APIGateway as API Gateway
    participant ALB as Application Load Balancer
    participant EC2
    participant Resources

    %% Main Flow
    ag->>WebApp: Access application
    WebApp->>ag: Display login interface
    ag->>WebApp: Enter credentials
    WebApp->>Cognito: Send authentication request
    
    alt Successful authentication
        Cognito-->>WebApp: Return session token
        WebApp-->>ag: Store session token in session storage
        WebApp-->>ag: Display authenticated interface
        ag->>WebApp: Request protected resource
        ag->>WebApp: Retrieve session token
        WebApp->>APIGateway: API call with session token
        APIGateway->>Cognito: Request to validate token
        Cognito->>Cognito: Validate token
        
        alt Valid token
            Cognito->>APIGateway: Valid token
            APIGateway->>ALB: Forward authenticated request
            ALB->>EC2: Route request to instance
            EC2->>Resources: Access protected resources
            Resources-->>EC2: Return requested data
            EC2-->>ALB: Return response
            ALB-->>APIGateway: Forward response
            APIGateway-->>WebApp: Return response
            WebApp-->>ag: Display requested information
        else Invalid/Expired token
            Cognito->>APIGateway: Invalid token
            APIGateway-->>WebApp: Return error response
            WebApp-->>ag: Clear session storage
            WebApp-->>ag: Redirect to login
        end
        
    else Invalid credentials
        Cognito-->>WebApp: Return authentication error
        WebApp-->>ag: Display error message
    else Cognito unavailable
        Cognito-->>WebApp: Connection error
        WebApp-->>ag: Display service unavailable message
    end
```

# whats


<!-- 4. Agent dashboard + Verify client identity (search)-->
+------------------------------------------------------------------------+
|                          Agent Dashboard                               |
+------------------------------------------------------------------------+
| [1] View Logs | [2] Update Account        |
+------------------------------------------------------------------------+
|                      Client Profile List                               |
+------------------------------------------------------------------------+
|                                              [ Create Client Profile ] |
| Search: [____________________]  [ Search ]                             |
+------------------------------------------------------------------------+
| Client ID  | Client Name   | Type     | Status   | View Details        |
+------------------------------------------------------------------------+
| 3001-ABCD   | John Doe      | Savings  | Active   |  [ View ]          |
