terraform {
  backend "s3" {
    bucket     = "cs301-t3-terraform-backend-2025"
    key        = "state/terraform.tfstate"
    region     = var.region
    access_key = var.access_key
    secret_key = var.secret_key
  }
}
