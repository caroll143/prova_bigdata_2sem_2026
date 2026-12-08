import argparse
import csv
import json
from pathlib import Path


POSITIVOS = set("""
excelente adorei recomendo otima rapida satisfeito
perfeito funcionou bem gostei muito bastante super qualidade
""".split())

NEGATIVOS = set("""
pessimo quebrou nao ruim defeito horrivel
decepcionado fraco perda
""".split())


def classificar_sentimento(tokens):
    positivos = sum(
        1 for token in tokens if token in POSITIVOS
    )

    negativos = sum(
        1 for token in tokens if token in NEGATIVOS
    )

    if positivos > negativos:
        return "pos"

    if negativos > positivos:
        return "neg"

    return "neu"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    resultados = []

    with open(args.input, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            review = json.loads(linha)

            review_id = review["review_id"]
            tokens = review["text"].split()

            sentimento = classificar_sentimento(tokens)

            resultados.append([
                review_id,
                len(tokens),
                sentimento
            ])

    resultados.sort(key=lambda item: item[0])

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
            "review_id",
            "tokens",
            "sentiment"
        ])

        writer.writerows(resultados)


if __name__ == "__main__":
    main()