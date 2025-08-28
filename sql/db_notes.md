![schema diagram](./image.png)
## Tables
### user(admin/agent)
Seperated into admin and agent tables as they have no common usecase
### admin
```sql
CREATE TABLE admin (
    admin_uuid BINARY(16) PRIMARY KEY,
    first_name VARCHAR(30) NOT NULL,
    last_name VARCHAR(30) NOT NULL,
    email VARCHAR(50) NOT NULL UNIQUE,
    session_token CHAR(64),
    password CHAR(64) NOT NULL,
    salt CHAR(16) NOT NULL,
    isRoot BOOLEAN NOT NULL,
    deleted BOOLEAN NOT NULL
);
```
`session_token`: incase we don't use a stateful load balancer.    
Even if we use a stateless lb, might want to move `session_token` into some sort of cache store like aws elasticache

## todo
- [x] nvarchar for name
- [x] Delete status
- [x] change email length to 320