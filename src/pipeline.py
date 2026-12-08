import argparse
import csv
import json
import subprocess
import tempfile
from pathlib import Path


RAIZ = Path(__file__).resolve().parent.parent


def executar_estagio(estagio, entrada, saida):
    subprocess.run(
        [
            "bash",
            str(RAIZ / "run.sh"),
            estagio,
            "--input",
            str(entrada),
            "--output",
            str(saida)
        ],
        check=True
    )


def ler_csv(caminho):
    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def ler_json(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    entrada = Path(args.input).resolve()
    saida = Path(args.output).resolve()

    saida.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as temporario:
        pasta = Path(temporario)

        executar_estagio(
            "wordcount",
            entrada / "titles.txt",
            pasta / "wordcount.csv"
        )

        executar_estagio(
            "stream",
            entrada / "events.jsonl",
            pasta / "stream.csv"
        )

        executar_estagio(
            "nosql",
            entrada / "products.json",
            pasta / "catalog_query.json"
        )

        executar_estagio(
            "rdd",
            entrada / "events.jsonl",
            pasta / "revenue_by_user.csv"
        )

        executar_estagio(
            "sql",
            entrada,
            pasta / "revenue_by_category.csv"
        )

        executar_estagio(
            "ml",
            entrada / "features.parquet",
            pasta / "ml_metrics.json"
        )

        executar_estagio(
            "nlp",
            entrada / "reviews.jsonl",
            pasta / "sentiment.csv"
        )

        executar_estagio(
            "dw",
            pasta / "revenue_by_category.csv",
            pasta / "top_categories.csv"
        )

        executar_estagio(
            "viz",
            pasta / "top_categories.csv",
            pasta / "dashboard_dataset.csv"
        )

        eventos = ler_csv(pasta / "stream.csv")

        event_counts = {
            linha["event_type"]: int(linha["count"])
            for linha in eventos
        }

        produtos = ler_json(pasta / "catalog_query.json")

        usuarios = ler_csv(pasta / "revenue_by_user.csv")

        categorias = ler_csv(pasta / "top_categories.csv")

        categorias.sort(key=lambda linha: int(linha["rank"]))

        categorias_ranqueadas = [
            linha["category"] for linha in categorias
        ]

        metricas = ler_json(pasta / "ml_metrics.json")

        sentimentos = {
            "neg": 0,
            "neu": 0,
            "pos": 0
        }

        for linha in ler_csv(pasta / "sentiment.csv"):
            sentimentos[linha["sentiment"]] += 1

        resumo = {
            "event_counts": event_counts,
            "products_por_categoria": produtos,
            "usuarios_com_receita": len(usuarios),
            "categorias_ranqueadas": categorias_ranqueadas,
            "top_category": (
                categorias_ranqueadas[0]
                if categorias_ranqueadas else None
            ),
            "ml_accuracy": float(metricas["accuracy"]),
            "sentiment_counts": sentimentos
        }

        with open(saida, "w", encoding="utf-8") as arquivo:
            json.dump(
                resumo,
                arquivo,
                ensure_ascii=False,
                sort_keys=True,
                indent=2
            )
            arquivo.write("\n")


if __name__ == "__main__":
    main()