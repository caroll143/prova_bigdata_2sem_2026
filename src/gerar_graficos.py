import csv
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


# Caminhos dos arquivos

ranking_path = Path("/app/entrega/top_categories.csv")
sentiment_path = Path("/app/entrega/sentiment.csv")
output_dir = Path("/app/docs/img")

# Cria a pasta de saída caso não exista

output_dir.mkdir(parents=True, exist_ok=True)


# Gráfico 1 - Receita por categoria

with open(ranking_path, encoding="utf-8-sig") as arquivo:
    dados = list(csv.DictReader(arquivo))

dados.sort(
    key=lambda item: float(item["revenue"]),
    reverse=True
)

categorias = [
    item["category"].capitalize()
    for item in dados
]

receitas = [
    float(item["revenue"])
    for item in dados
]

plt.figure(figsize=(10, 6))

plt.bar(categorias, receitas, color="steelblue")

plt.title("Receita por categoria")
plt.xlabel("Categorias")
plt.ylabel("Receita (R$)")

plt.tight_layout()

plt.savefig(
    output_dir / "receita_por_categoria.png",
    dpi=150
)

plt.close()


# Gráfico 2 - Distribuição dos sentimentos

with open(sentiment_path, encoding="utf-8-sig") as arquivo:
    dados = list(csv.DictReader(arquivo))

contagem = Counter(
    item["sentiment"] for item in dados
)

sentimentos = sorted(contagem.keys())

quantidades = [
    contagem[sentimento]
    for sentimento in sentimentos
]

plt.figure(figsize=(10, 6))

plt.bar(
    sentimentos,
    quantidades,
    color="seagreen"
)

plt.title("Distribuição de sentimentos")
plt.xlabel("Sentimentos")
plt.ylabel("Quantidade")

plt.tight_layout()

plt.savefig(
    output_dir / "distribuicao_sentimentos.png",
    dpi=150
)

plt.close()


print("Gráficos gerados com sucesso!")
print(output_dir / "receita_por_categoria.png")
print(output_dir / "distribuicao_sentimentos.png")