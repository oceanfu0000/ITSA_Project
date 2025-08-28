# Create a hosted zone for the domain
resource "aws_route53_zone" "main" {
  name = "itsag1t3.com"
}

# Create an A record pointing to the ALB
# resource "aws_route53_record" "alb" {
#   zone_id = aws_route53_zone.main.zone_id
#   name    = "alb.itsag1t3.com" #var.domain_name
#   type    = "A"

#   alias {
#     name                   = aws_lb.main.dns_name
#     zone_id                = aws_lb.main.zone_id
#     evaluate_target_health = true
#   }
# }

# Create a A record pointing to the CloudFront distribution
resource "aws_route53_record" "cloudfront" {
  zone_id = aws_route53_zone.main.zone_id
  name    = "www.itsag1t3.com"
  type    = "A"

  alias {
    name                   = aws_cloudfront_distribution.s3_distribution.domain_name
    zone_id                = aws_cloudfront_distribution.s3_distribution.hosted_zone_id
    evaluate_target_health = false
  }
}