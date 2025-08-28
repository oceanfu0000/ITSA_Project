resource "aws_cognito_user_pool" "main" {
  name = "main-user-pool"

  password_policy {
    minimum_length    = 8
    require_lowercase = true
    require_numbers   = true
    require_symbols   = true
    require_uppercase = true
  }

  # Disable user sign-up (no self-registration)
  admin_create_user_config {
    allow_admin_create_user_only = true
    invite_message_template {
      email_message = "Your CRM Account has been created.\n<br> Username: {username}\n<br> Tempoary Password: {####}"
      email_subject = "Your CRM Account has been created"
      sms_message   = "Your CRM Account has been created.\n Username: {username}\n Tempoary Password: {####}"
    }
  }
}

resource "aws_cognito_user_pool_client" "client" {
  name         = "alb-client"
  user_pool_id = aws_cognito_user_pool.main.id

  generate_secret = true # Enable client secret generation

  allowed_oauth_flows                  = ["code"]
  allowed_oauth_flows_user_pool_client = true
  allowed_oauth_scopes                 = ["openid", "email", "profile"]

  callback_urls = [
    "https://${var.domain_name}/oauth2/idpresponse",
    "https://${var.domain_name}/apiv1/oauth2/idpresponse"
  ]
  logout_urls = ["https://www.itsag1t3.com/"] #point logout url to cdn webbapp this should be dynamicly set but i'll figure that out later

  supported_identity_providers = ["COGNITO"]

  # Enable token revocation for better security
  enable_token_revocation = true

  # Explicitly set the auth flows
  explicit_auth_flows = [
    "ALLOW_REFRESH_TOKEN_AUTH",
    "ALLOW_USER_PASSWORD_AUTH"
  ]
}

resource "aws_cognito_user_pool_domain" "main" {
  domain       = var.cognito_domain
  user_pool_id = aws_cognito_user_pool.main.id
}
