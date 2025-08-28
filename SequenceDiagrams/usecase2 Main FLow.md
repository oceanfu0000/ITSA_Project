``` mermaid
sequenceDiagram
    participant ag as Agent(browser)
    participant WebApp as Web App (S3)
    participant Cognito
    participant APIGateway as API Gateway
    participant ALB as Application Load Balancer
    participant EC2
    participant Resources

    ag->>WebApp: Access application
    WebApp->>ag: Display login interface
    ag->>WebApp: Enter credentials
    WebApp->>Cognito: Send authentication request
    
    Cognito-->>WebApp: Return session token
    WebApp-->>ag: Store session token in session storage
    WebApp-->>ag: Display authenticated interface
    ag->>WebApp: Request protected resource
    ag->>WebApp: Retrieve session token
    WebApp->>APIGateway: API call with session token
    APIGateway->>Cognito: Request to validate token
    Cognito->>Cognito: Validate token
        
    Cognito->>APIGateway: Valid token
    APIGateway->>ALB: Forward authenticated request
    ALB->>EC2: Route request to instance
    EC2->>Resources: Access protected resources
    Resources-->>EC2: Return requested data
    EC2-->>ALB: Return response
    ALB-->>APIGateway: Forward response
    APIGateway-->>WebApp: Return response
    WebApp-->>ag: Display requested information
```