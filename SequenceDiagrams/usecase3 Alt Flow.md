``` mermaid
sequenceDiagram
    participant Agent
    participant APIGateway
    participant lb as Load Balancer
    participant EC2 as CRM <br> Service
    participant db as AuroraDB
    participant Backup as Secondary <br> AuroraDB
    Participant ses as Simple Email <br> Service
    Participant sms as Simple Messaging <br> Service

    Agent ->> APIGateway: Request to update client information
    APIGateway ->> lb: Forward request
    lb ->> EC2: Forward request
    EC2 ->> EC2: Validate fields

    alt Validation Failure
        EC2 -->> lb: Return Validation Error
        lb -->> APIGateway: Return Validation Error
        APIGateway -->> Agent: Update Failed - Invalid Data
    else Validation Success
        EC2 ->> db: Update Client Information <br> and Log update request
        alt Database Update Failure
            db -->> EC2: Update Failed
            EC2 -->> lb: Return Update Failure
            lb -->> APIGateway: Return Update Failure
            APIGateway -->> Agent: Update Failed - Database Error
        else Database Update Success
            db -->> EC2: Success
            db -) Backup: Replication
            EC2 -) ses: Send email to client
            EC2 --) lb: Return Success status (200)
            lb --) APIGateway: Return Success status (200)
            APIGateway --) Agent: Update successfully created
            
            alt Email Notification Failure
                ses -->> EC2: Email Send Failed
                EC2 ->> db: Log Email Failure
            else Email Notification Success
                ses ->> ses: Sends email
                ses -) sms: Email successfully <br> sent
                sms -) EC2: Email successfully sent
                EC2 ->> db: Update client log
            end
        end
    end

```
