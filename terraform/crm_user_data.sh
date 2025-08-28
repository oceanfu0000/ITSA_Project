#!/bin/bash

dnf update -y
dnf install git -y
dnf install python3.11 -y
dnf install python3.11-pip -y

sudo yum groupinstall -y "Development Tools"
sudo dnf install -y pkg-config
sudo yum install -y gcc
sudo yum install -y mysql-devel
sudo dnf install -y mariadb105-devel
sudo dnf install -y python3-devel
sudo yum install -y python3.11-devel

echo "${gh_token}" >> /var/log/user-data.log
#### add git repo pulling stuff here
git clone https://${gh_token}@github.com/cs301-itsa/project-2024-25t2-project-2024-25t2-g1-t3.git
cd project-2024-25t2-project-2024-25t2-g1-t3/crm_service
echo -n "DATABASE_URL=${aurora_db_conn_str}" > .env
##### TODO: include new envs
python3.11 -m pip install -r requirements.txt
python3.11 -m pip install flask
python3.11 -m pip install flask_restx
python3.11 -m pip install boto3
chmod +x run.py
sudo nohup sudo python3.11 run.py &

## reload cloud init
# cloud-init clean --logs
# cloud-init init
# cloud-init modules --mode config
# cloud-init modules --mode final

# sudo cloud-init clean --logs
# sudo cloud-init init
# sudo cloud-init modules --mode config
# sudo cloud-init modules --mode final
