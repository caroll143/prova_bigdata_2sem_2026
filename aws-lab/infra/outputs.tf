output "bucket_name" {
  description = "Nome do bucket S3"
  value       = var.bucket_name
}

output "glue_job_name" {
  description = "Nome do Glue Job"
  value       = aws_glue_job.etl.name
}

output "database_name" {
  description = "Nome do banco de dados Glue Catalog"
  value       = aws_glue_catalog_database.mercadofacil.name
}

output "crawler_name" {
  description = "Nome do Glue Crawler"
  value       = aws_glue_crawler.gold.name
}