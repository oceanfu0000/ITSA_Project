# Alt Flow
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