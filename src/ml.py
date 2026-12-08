import argparse
import json
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    dados = pd.read_parquet(args.input)

    # Features na ordem exigida pelo professor
    X = dados[["price", "price_ratio", "user_bucket"]]

    # Variavel alvo
    y = dados["converteu"]

    # Divisao entre treino e teste
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.3,
        random_state=42,
        shuffle=True
    )

    # Treinamento
    modelo = DecisionTreeClassifier(random_state=42)
    modelo.fit(X_train, y_train)

    # Avaliacao
    previsoes = modelo.predict(X_test)
    accuracy = round(float(accuracy_score(y_test, previsoes)), 4)

    resultado = {
        "accuracy": accuracy
    }

    caminho_saida = Path(args.output)
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)

    with open(caminho_saida, "w", encoding="utf-8") as arquivo:
        json.dump(resultado, arquivo, sort_keys=True, indent=2)
        arquivo.write("\n")


if __name__ == "__main__":
    main()