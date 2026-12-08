import sys
import argparse

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.window import Window
from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    LongType,
    DecimalType
)


# 1. Configuração do ambiente de execução

is_aws = "--JOB_NAME" in sys.argv

job = None

if is_aws:

    from awsglue.utils import getResolvedOptions
    from awsglue.context import GlueContext
    from awsglue.job import Job
    from pyspark.context import SparkContext

    args = getResolvedOptions(
        sys.argv,
        [
            "JOB_NAME",
            "RAW_PATH",
            "SILVER_PATH",
            "GOLD_PATH",
            "QUARANTINE_PATH"
        ]
    )

    sc = SparkContext.getOrCreate()
    glue_context = GlueContext(sc)
    spark = glue_context.spark_session

    job = Job(glue_context)
    job.init(args["JOB_NAME"], args)

    print("Executando no AWS Glue.")

else:

    parser = argparse.ArgumentParser()

    parser.add_argument("--RAW_PATH", required=True)
    parser.add_argument("--SILVER_PATH", required=True)
    parser.add_argument("--GOLD_PATH", required=True)
    parser.add_argument("--QUARANTINE_PATH", required=True)

    args = vars(parser.parse_args())

    spark = (
        SparkSession.builder
        .appName("MercadoFacil-ETL")
        .master("local[*]")
        .getOrCreate()
    )

    print("Executando no ambiente local.")


spark.conf.set("spark.sql.ansi.enabled", "false")

raw_path = args["RAW_PATH"].rstrip("/")
silver_path = args["SILVER_PATH"].rstrip("/")
gold_path = args["GOLD_PATH"].rstrip("/")
quarantine_path = args["QUARANTINE_PATH"].rstrip("/")


# 2. Leitura dos dados da camada Raw

events_raw = spark.read.json(
    f"{raw_path}/events.jsonl"
)

products = spark.read.option(
    "multiLine", "true"
).json(
    f"{raw_path}/products.json"
)


# 3. Definição dos tipos dos dados

schema = StructType([
    StructField("event_id", StringType(), True),
    StructField("user_id", LongType(), True),
    StructField("product_id", LongType(), True),
    StructField("event_type", StringType(), True),
    StructField("price", DecimalType(18, 2), True),
    StructField("ts", LongType(), True)
])

events = events_raw

# Preserva os valores originais para a quarentena

for field in schema.fields:
    events = events.withColumn(
        f"{field.name}_original",
        F.col(field.name).cast("string")
    )

# Converte os campos para os tipos definidos

for field in schema.fields:
    events = events.withColumn(
        field.name,
        F.col(field.name).cast(field.dataType)
    )


# 4. Validações da camada Silver

valid_event_types = [
    "view",
    "add_to_cart",
    "purchase"
]

# Identificadores nulos

id_nulo = (
    F.col("event_id_original").isNull()
    | F.col("user_id_original").isNull()
    | F.col("product_id_original").isNull()
    | (F.trim(F.col("event_id")) == "")
)

# Tipos incompatíveis

tipo_invalido = F.lit(False)

for field in schema.fields:
    tipo_invalido = tipo_invalido | (
        F.col(f"{field.name}_original").isNotNull()
        & F.col(field.name).isNull()
    )

# Evento fora do domínio

event_type_invalido = (
    F.col("event_type").isNull()
    | ~F.col("event_type").isin(valid_event_types)
)

# Preço inválido

preco_invalido = (
    F.col("price").isNull()
    | (F.col("price") < 0)
)

# Timestamp inválido

timestamp_invalido = (
    F.col("ts").isNull()
    | (F.col("ts") <= 0)
)

# Identifica o motivo da rejeição

events = events.withColumn(
    "motivo_rejeicao",
    F.when(id_nulo, "id_nulo")
    .when(tipo_invalido, "tipo_invalido")
    .when(event_type_invalido, "event_type_invalido")
    .when(preco_invalido, "preco_invalido")
    .when(timestamp_invalido, "timestamp_invalido")
    .otherwise(F.lit(None).cast("string"))
)

# Separa registros válidos e inválidos

invalid_events = events.filter(
    F.col("motivo_rejeicao").isNotNull()
)

valid_events = events.filter(
    F.col("motivo_rejeicao").isNull()
)


# 5. Tratamento de eventos duplicados

window = Window.partitionBy("event_id").orderBy(
    F.col("ts").asc(),
    F.col("user_id").asc(),
    F.col("product_id").asc(),
    F.col("event_type").asc(),
    F.col("price").asc()
)

valid_events = valid_events.withColumn(
    "row_number",
    F.row_number().over(window)
)

duplicate_events = valid_events.filter(
    F.col("row_number") > 1
).drop("row_number")

duplicate_events = duplicate_events.withColumn(
    "motivo_rejeicao",
    F.lit("evento_duplicado")
)

valid_events = valid_events.filter(
    F.col("row_number") == 1
).drop("row_number")


# 6. Quarentena

quarantine = invalid_events.unionByName(
    duplicate_events
)

quarantine.write.mode("overwrite").parquet(
    quarantine_path
)


# 7. Camada Silver

silver = valid_events.select(
    "event_id",
    "user_id",
    "product_id",
    "event_type",
    "price",
    "ts"
)

silver.write.mode("overwrite").parquet(
    f"{silver_path}/events"
)

# Leitura dos dados processados

silver = spark.read.parquet(
    f"{silver_path}/events"
)


# 8. Preparação do catálogo de produtos

products = products.select(
    F.col("product_id").cast("long").alias("product_id"),
    F.col("category").cast("string").alias("category")
)

products = products.filter(
    F.col("product_id").isNotNull()
).dropDuplicates(["product_id"])


# 9. Gold - Receita por categoria

receita_por_categoria = (
    silver
    .filter(F.col("event_type") == "purchase")
    .join(products, on="product_id", how="inner")
    .groupBy("category")
    .agg(
        F.sum("price").alias("revenue")
    )
)

receita_por_categoria.write.mode(
    "overwrite"
).parquet(
    f"{gold_path}/receita_por_categoria"
)


# 10. Gold - Eventos por tipo

eventos_por_tipo = (
    silver
    .groupBy("event_type")
    .agg(
        F.count("*").alias("count")
    )
)

eventos_por_tipo.write.mode(
    "overwrite"
).parquet(
    f"{gold_path}/eventos_por_tipo"
)


# 11. Resultados do processamento

print("Total de eventos válidos:", silver.count())

print("Total de eventos rejeitados:", quarantine.count())

print("Receita por categoria:")
receita_por_categoria.show()

print("Eventos por tipo:")
eventos_por_tipo.show()

print("Motivos de rejeição:")
quarantine.groupBy("motivo_rejeicao").count().show()

print("ETL finalizado com sucesso.")

if is_aws:
    job.commit()
else:
    spark.stop()