import argparse
import csv
from collections import defaultdict
from pathlib import Path


def main():
    # Argumentos
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    # Leitura
    with open(args.input, "r", encoding="utf-8") as arquivo:
        texto = arquivo.read()

    # Map
    mapeamento = [(palavra, 1) for palavra in texto.split()]

    # Shuffle
    grupos = defaultdict(list)

    for palavra, valor in mapeamento:
        grupos[palavra].append(valor)

    # Reduce
    contagens = [
        (palavra, sum(valores))
        for palavra, valores in grupos.items()
    ]

    # Ordenação
    resultados = sorted(
        contagens,
        key=lambda item: (-item[1], item[0])
    )

    # Escrita
    caminho_saida = Path(args.output)
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)

    with open(
        caminho_saida, "w", encoding="utf-8", newline=""
    ) as arquivo:
        writer = csv.writer(arquivo, lineterminator="\n")
        writer.writerow(["word", "count"])
        writer.writerows(resultados)


if __name__ == "__main__":
    main()