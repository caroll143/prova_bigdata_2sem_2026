import argparse
import csv
from decimal import Decimal
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    categorias = []

    with open(args.input, "r", encoding="utf-8", newline="") as arquivo:
        reader = csv.DictReader(arquivo)

        for linha in reader:
            categorias.append({
                "category": linha["category"],
                "revenue": Decimal(linha["revenue"]),
                "rank": int(linha["rank"])
            })

    receita_total = sum(
        (item["revenue"] for item in categorias),
        Decimal("0")
    )

    categorias.sort(key=lambda item: item["rank"])

    caminho_saida = Path(args.output)
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)

    with open(caminho_saida, "w", encoding="utf-8", newline="") as arquivo:
        writer = csv.writer(arquivo, lineterminator="\n")

        writer.writerow([
            "category",
            "revenue",
            "rank",
            "pct_share"
        ])

        for categoria in categorias:
            receita = categoria["revenue"]

            if receita_total == 0:
                percentual = Decimal("0")
            else:
                percentual = (receita / receita_total) * 100

            writer.writerow([
                categoria["category"],
                f"{receita:.2f}",
                categoria["rank"],
                f"{percentual:.2f}"
            ])


if __name__ == "__main__":
    main()