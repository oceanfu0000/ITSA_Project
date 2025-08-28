# S3 bucket for CRM document storage
resource "aws_s3_bucket" "crm_documents" {
  bucket = "cs301-t3-store-crm-documents"

  # Prevent accidental deletion of this S3 bucket
  lifecycle {
    prevent_destroy = true
  }
}

# Enable server-side encryption by default
resource "aws_s3_bucket_server_side_encryption_configuration" "crm_documents_encryption" {
  bucket = aws_s3_bucket.crm_documents.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# Block public access to the bucket
resource "aws_s3_bucket_public_access_block" "crm_documents_public_access_block" {
  bucket = aws_s3_bucket.crm_documents.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# Bucket policy to allow access from CRM EC2 instance
resource "aws_s3_bucket_policy" "crm_documents_policy" {
  bucket = aws_s3_bucket.crm_documents.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid       = "AllowCRMEC2Access"
        Effect    = "Allow"
        Principal = {
          AWS = aws_iam_role.ec2_crm_role.arn
        }
        Action = [
          "s3:PutObject",
          "s3:GetObject",
          "s3:DeleteObject",
          "s3:ListBucket"
        ]
        Resource = [
          aws_s3_bucket.crm_documents.arn,
          "${aws_s3_bucket.crm_documents.arn}/*"
        ]
      }
    ]
  })
}