import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


def main():
    # Argumentos
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    contagens = defaultdict(int)

    # Leitura incremental
    with open(args.input, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            evento = json.loads(linha)
            event_type = evento["event_type"]

            contagens[event_type] += 1

    # Ordenação alfabética
    resultados = sorted(contagens.items())

    # Escrita do CSV
    caminho_saida = Path(args.output)
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)

    with open(
        caminho_saida, "w", encoding="utf-8", newline=""
    ) as arquivo:
        writer = csv.writer(arquivo, lineterminator="\n")
        writer.writerow(["event_type", "count"])
        writer.writerows(resultados)


if __name__ == "__main__":
    main()