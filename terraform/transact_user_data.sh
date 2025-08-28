#!/bin/bash
echo "${gh_token}" >> /var/log/user-data.log
#### add git repo pulling stuff here
git clone https://${gh_token}@github.com/cs301-itsa/project-2024-25t2-project-2024-25t2-g1-t3.git
cd project-2024-25t2-project-2024-25t2-g1-t3/test_crm_microservice
apt update -y
apt install -y python3 python3-pip
pip3 install flask
sudo nohup sudo python3 trans.py &

## reload cloud init
# cloud-init clean --logs
# cloud-init init
# cloud-init modules --mode config
# cloud-init modules --mode final
