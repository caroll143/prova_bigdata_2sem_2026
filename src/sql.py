import argparse
import csv
from pathlib import Path

from pyspark.sql import SparkSession


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    spark = (
        SparkSession.builder
        .appName("MercadoFacil-SQL")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    try:
        diretorio = Path(args.input)

        # Leitura dos arquivos Parquet
        eventos = spark.read.parquet(
            str(diretorio / "events.parquet")
        )

        produtos = spark.read.parquet(
            str(diretorio / "products.parquet")
        )

        # Criacao das views temporarias
        eventos.createOrReplaceTempView("events")
        produtos.createOrReplaceTempView("products")

        # Consulta SQL
        resultado = spark.sql("""
            SELECT
                p.category AS category,
                SUM(
                    CAST(e.price AS DECIMAL(20, 2))
                ) AS revenue
            FROM events e
            INNER JOIN products p
                ON e.product_id = p.product_id
            WHERE e.event_type = 'purchase'
            GROUP BY p.category
            ORDER BY p.category ASC
        """)

        # Escrita em um unico CSV
        caminho_saida = Path(args.output)

        caminho_saida.parent.mkdir(
            parents=True, exist_ok=True
        )

        with open(
            caminho_saida,
            "w",
            encoding="utf-8",
            newline=""
        ) as arquivo:
            writer = csv.writer(
                arquivo, lineterminator="\n"
            )

            writer.writerow(["category", "revenue"])

            for linha in resultado.toLocalIterator():
                writer.writerow([
                    linha["category"],
                    f"{linha['revenue']:.2f}"
                ])

    finally:
        spark.stop()


if __name__ == "__main__":
    main()