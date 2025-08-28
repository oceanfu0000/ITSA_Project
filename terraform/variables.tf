variable "access_key" {
  sensitive = true
}
variable "secret_key" {
  sensitive = true
}
variable "region" {
  default = "ap-southeast-1"
}

variable "gh_token" {
  sensitive = true
}

variable "aurora_db_conn_str" {
  sensitive = true
}

variable "availability_zone_a" {
  default = "ap-southeast-1a"
}

variable "availability_zone_b" {
  default = "ap-southeast-1b"
}

variable "domain_name" {
  type        = string
  description = "Domain name for the application"
  default     = "www.itsag1t3.com"
}

variable "cognito_domain" {
  type        = string
  description = "Domain prefix for Cognito user pool"
  default     = "itsag1t3"
}

variable "certificate_arn" {
  type        = string
  description = "ARN of the SSL certificate for HTTPS"
  default     = "arn:aws:acm:ap-southeast-1:148484133023:certificate/4b3df602-2a81-4778-b6cb-7147282f9015"
}

variable "certificate_arn_us_east_1" {
  type        = string
  description = "ARN of the SSL certificate for HTTPS in us-east-1 for cloudfront"
  default     = "arn:aws:acm:us-east-1:148484133023:certificate/81c948c2-9418-4533-9664-c30b87e5c138"
}
