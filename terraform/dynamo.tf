resource "aws_dynamodb_table" "transaction_table" {
  name           = "transaction-table"
  billing_mode   = "PAY_PER_REQUEST" 
  hash_key       = "account_uuid"
  range_key      = "transaction_id"
  
  attribute {
    name = "account_uuid"
    type = "S" 
  }

  attribute {
    name = "transaction_id"
    type = "S"  
  }

  attribute {
    name = "transaction_type"
    type = "S"  
  }

  attribute {
    name = "date"
    type = "S" 
  }

  attribute {
    name = "status"
    type = "S"  
  }

  # Global Secondary Index for querying by date
  global_secondary_index {
    name               = "DateIndex"
    hash_key           = "date"
    range_key         = "transaction_type"
    projection_type    = "ALL"
  }

  # Global Secondary Index for querying by status
  global_secondary_index {
    name               = "StatusIndex"
    hash_key           = "status"
    range_key         = "date"
    projection_type    = "ALL"
  }

  # Global Secondary Index for querying by transaction type
  global_secondary_index {
    name               = "TransactionTypeIndex"
    hash_key           = "transaction_type"
    range_key         = "date"
    projection_type    = "ALL"
  }

  # Global Secondary Index for direct transaction lookup
  global_secondary_index {
    name               = "TransactionIdIndex"
    hash_key           = "transaction_id"
    projection_type    = "ALL"
  }

  # Enable point-in-time recovery for data protection
  point_in_time_recovery {
    enabled = true
  }

  # Enable server-side encryption
  server_side_encryption {
    enabled = true
  }
}

# Optional: Add auto-scaling configuration if you want to switch to provisioned capacity
# resource "aws_appautoscaling_target" "dynamodb_table_read_target" {
#   max_capacity       = 100
#   min_capacity       = 5
#   resource_id        = "table/${aws_dynamodb_table.main_table.name}"
#   scalable_dimension = "dynamodb:table:ReadCapacityUnits"
#   service_namespace  = "dynamodb"
# }
