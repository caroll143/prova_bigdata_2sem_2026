variable "bucket_name" {
  description = "Nome exclusivo do bucket S3 do projeto MercadoFacil"
  type        = string
}

variable "lab_role_arn" {
  description = "ARN da LabRole existente no AWS Academy"
  type        = string
}