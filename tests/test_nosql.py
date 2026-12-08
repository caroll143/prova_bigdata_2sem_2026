import json

from src.nosql import parse, printer, agregar_por_categoria


def test_round_trip():
    entrada = json.dumps([
        {
            "product_id": "2000",
            "category": "eletronicos",
            "brand": "acme",
            "price": "373.36",
            "title": "mega tenis acme"
        }
    ])

    primeira_leitura = parse(entrada)
    serializado = printer(primeira_leitura)
    segunda_leitura = parse(serializado)

    assert segunda_leitura == primeira_leitura

    assert type(primeira_leitura[0]["product_id"]) is int
    assert type(primeira_leitura[0]["price"]) is float

    assert list(primeira_leitura[0].keys()) == [
        "product_id",
        "category",
        "brand",
        "price",
        "title"
    ]


def test_agregacao_por_categoria():
    catalogo = [
        {"category": "moda"},
        {"category": "livros"},
        {"category": "moda"}
    ]

    assert agregar_por_categoria(catalogo) == {
        "livros": 1,
        "moda": 2
    }