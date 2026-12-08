import argparse
import json
from collections import defaultdict
from pathlib import Path


def parse(texto):
    produtos = json.loads(texto)

    catalogo = []

    for produto in produtos:
        documento = {
            "product_id": int(produto["product_id"]),
            "category": produto["category"],
            "brand": produto["brand"],
            "price": float(produto["price"]),
            "title": produto["title"]
        }

        catalogo.append(documento)

    return catalogo


def printer(catalogo):
    return json.dumps(
        catalogo,
        ensure_ascii=False,
        indent=2
    )


def agregar_por_categoria(catalogo):
    # Modelo NoSQL orientado a documentos
    colecao = defaultdict(list)

    for documento in catalogo:
        colecao[documento["category"]].append(documento)

    # Consulta agregada por categoria
    resultado = {
        categoria: len(documentos)
        for categoria, documentos in colecao.items()
    }

    return resultado


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    # Leitura e normalizacao do catalogo
    with open(args.input, "r", encoding="utf-8") as arquivo:
        catalogo = parse(arquivo.read())

    # Agregacao
    resultado = agregar_por_categoria(catalogo)

    # Escrita do JSON
    caminho_saida = Path(args.output)
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)

    with open(
        caminho_saida, "w", encoding="utf-8", newline="\n"
    ) as arquivo:
        json.dump(
            resultado,
            arquivo,
            ensure_ascii=False,
            sort_keys=True,
            indent=2
        )
        arquivo.write("\n")


if __name__ == "__main__":
    main()