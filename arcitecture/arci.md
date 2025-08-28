``` mermaid
architecture-beta
    group api(logos:aws-lambda)[API]
    group vpc(logos:aws-vpc)[VPC]
    group region[Region]
    group zone1[Availability Zone 1]
    group scale[Scaling Group]

    service db(logos:aws-aurora)[Database] in api
    service disk1(logos:aws-glacier)[Storage] in api
    service disk2(logos:aws-s3)[Storage] in api

    service server(logos:aws-ec2)[Server] in api
    service ec2sg(logos:aws-scale)

    db:L -- R:server
    disk1:T -- B:server
    disk2:T -- B:db

```