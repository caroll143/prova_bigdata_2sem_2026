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

    with open(
        args.input,
        "r",
        encoding="utf-8",
        newline=""
    ) as arquivo:
        reader = csv.DictReader(arquivo)

        for linha in reader:
            categorias.append({
                "category": linha["category"],
                "revenue": Decimal(linha["revenue"])
            })

    # Receita decrescente e categoria crescente
    categorias.sort(
        key=lambda item: (
            -item["revenue"],
            item["category"]
        )
    )

    # Selecionar as cinco maiores receitas
    top_categorias = categorias[:5]

    caminho_saida = Path(args.output)
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)

    with open(
        caminho_saida,
        "w",
        encoding="utf-8",
        newline=""
    ) as arquivo:
        writer = csv.writer(arquivo, lineterminator="\n")

        writer.writerow([
            "category",
            "revenue",
            "rank"
        ])

        for rank, categoria in enumerate(
            top_categorias, start=1
        ):
            writer.writerow([
                categoria["category"],
                f"{categoria['revenue']:.2f}",
                rank
            ])


if __name__ == "__main__":
    main()