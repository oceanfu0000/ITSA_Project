## Agent Creates Customer
``` mermaid
sequenceDiagram
	Actor ag as Agent
	Participant wb as Web Browser
	Participant api as API <br> Gateway
	Participant co as Cognito
	Participant lb as Load Balancer
	Participant ec2 as CRM Service
	Participant db as AuroraDB
	Participant db2 as Secondary <br> AuroraDB
	Participant ses as Simple Email <br> Service
	Participant sms as Simple Messaging <br> Service
	
	ag ->> wb: Input and submits <br> new client details
	wb ->> wb: Validate input
	wb ->> api: POST /CreateClient
	api ->> co: Validate credentials
	co -->> api: Success
	api ->> lb: POST /CreateClient
	lb ->> ec2: POST /CreateClient
	ec2 ->> ec2: Validate input
	ec2 ->> db: Add new client
	db -->> ec2: Success
	db -) db2: Replication
	ec2 -) ses: Send email to client
	ec2 -->> lb: Success 
	lb -->> api: Success 
	api -->> wb: Success 
	ses ->> ses: Sends email
	ses -) sms: Email successfully <br> sent
	sms -) ec2: Email successfully sent
	ec2 ->> db: Update client log
    db -) db2: Replication
```