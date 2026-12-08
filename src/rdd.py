import argparse
import csv
import json
from decimal import Decimal
from pathlib import Path

from pyspark import SparkConf, SparkContext


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    conf = SparkConf().setAppName(
        "MercadoFacil-RDD"
    ).setMaster("local[*]")

    sc = SparkContext(conf=conf)
    sc.setLogLevel("ERROR")

    try:
        # Leitura distribuida
        eventos = sc.textFile(args.input).map(json.loads)

        # Filtrar somente compras
        compras = eventos.filter(
            lambda evento: evento["event_type"] == "purchase"
        )

        # Mapear usuario e preco
        pares = compras.map(
            lambda evento: (
                int(evento["user_id"]),
                Decimal(str(evento["price"]))
            )
        )

        # Agregar e ordenar
        receitas = pares.reduceByKey(
            lambda a, b: a + b
        ).sortByKey(ascending=True)

        resultados = receitas.collect()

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

            writer.writerow(["user_id", "revenue"])

            for user_id, revenue in resultados:
                writer.writerow([
                    user_id,
                    f"{revenue:.2f}"
                ])

    finally:
        sc.stop()


if __name__ == "__main__":
    main()