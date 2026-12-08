terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "5.31.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

# Bucket S3 gerenciado pela AWS CLI

resource "terraform_data" "bucket" {
  input = var.bucket_name

  triggers_replace = [var.bucket_name]

  # Criacao do bucket
  provisioner "local-exec" {
    command = "aws s3 mb s3://${self.input} --region us-east-1"
  }

  # Bloqueio de acesso publico
  provisioner "local-exec" {
    command = "aws s3api put-public-access-block --bucket ${self.input} --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true --region us-east-1"
  }

  # Remocao do bucket
  provisioner "local-exec" {
    when    = destroy
    command = "aws s3 rb s3://${self.input} --force --region us-east-1"
  }
}

# Upload do script ETL

resource "terraform_data" "etl_script" {
  triggers_replace = [
    var.bucket_name,
    filesha256("${path.module}/../job/etl.py")
  ]

  provisioner "local-exec" {
    command = "aws s3 cp \"${path.module}/../job/etl.py\" s3://${var.bucket_name}/scripts/etl.py"
  }

  depends_on = [terraform_data.bucket]
}

# Banco de dados do Glue Catalog

resource "aws_glue_catalog_database" "mercadofacil" {
  name = "mercadofacil_3925000"
}

# Glue Job

resource "aws_glue_job" "etl" {
  name     = "mercadofacil-etl-3925000"
  role_arn = var.lab_role_arn

  glue_version      = "4.0"
  worker_type       = "G.1X"
  number_of_workers = 2
  timeout           = 30
  max_retries       = 0

  command {
    name            = "glueetl"
    script_location = "s3://${var.bucket_name}/scripts/etl.py"
    python_version  = "3"
  }

  default_arguments = {
    "--job-language"        = "python"
    "--RAW_PATH"            = "s3://${var.bucket_name}/raw"
    "--SILVER_PATH"         = "s3://${var.bucket_name}/silver"
    "--GOLD_PATH"           = "s3://${var.bucket_name}/gold"
    "--QUARANTINE_PATH"     = "s3://${var.bucket_name}/quarentena"
    "--TempDir"             = "s3://${var.bucket_name}/temp/"
    "--enable-metrics"      = "true"
    "--job-bookmark-option" = "job-bookmark-disable"
  }

  depends_on = [terraform_data.etl_script]
}

# Crawler para catalogar as tabelas Gold

resource "aws_glue_crawler" "gold" {
  name          = "mercadofacil-gold-3925000"
  database_name = aws_glue_catalog_database.mercadofacil.name
  role          = var.lab_role_arn

  s3_target {
    path = "s3://${var.bucket_name}/gold/receita_por_categoria/"
  }

  s3_target {
    path = "s3://${var.bucket_name}/gold/eventos_por_tipo/"
  }

  depends_on = [terraform_data.bucket]
}
