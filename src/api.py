import argparse
import csv
import json
from decimal import Decimal
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, unquote


def ler_csv(caminho):
    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def carregar_dados(diretorio):
    receitas = ler_csv(
        diretorio / "revenue_by_category.csv"
    )

    receitas = [
        {
            "category": linha["category"],
            "revenue": f"{Decimal(linha['revenue']):.2f}"
        }
        for linha in receitas
    ]

    receitas.sort(key=lambda linha: linha["category"])

    ranking = ler_csv(
        diretorio / "top_categories.csv"
    )

    dashboard = ler_csv(
        diretorio / "dashboard_dataset.csv"
    )

    dashboard = [
        {
            "category": linha["category"],
            "revenue": f"{Decimal(linha['revenue']):.2f}",
            "rank": int(linha["rank"]),
            "pct_share": f"{Decimal(linha['pct_share']):.2f}"
        }
        for linha in dashboard
    ]

    dashboard.sort(key=lambda linha: linha["rank"])

    with open(
        diretorio / "pipeline_summary.json",
        "r",
        encoding="utf-8"
    ) as arquivo:
        resumo = json.load(arquivo)

    return {
        "receitas": receitas,
        "ranking": ranking,
        "dashboard": dashboard,
        "resumo": resumo
    }


class APIHandler(BaseHTTPRequestHandler):

    def responder(self, status, dados):
        corpo = json.dumps(
            dados,
            ensure_ascii=False,
            sort_keys=True
        ).encode("utf-8")

        self.send_response(status)

        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )

        self.send_header("Content-Length", str(len(corpo)))

        self.end_headers()

        if self.command != "HEAD":
            self.wfile.write(corpo)

    def do_GET(self):
        caminho = unquote(urlparse(self.path).path)
        dados = self.server.dados

        if caminho == "/health":
            self.responder(200, {"status": "ok"})

        elif caminho == "/receita-por-categoria":
            self.responder(200, dados["receitas"])

        elif caminho.startswith("/receita-por-categoria/"):
            categoria = caminho.split("/", 2)[2]

            for linha in dados["receitas"]:
                if linha["category"] == categoria:
                    self.responder(200, linha)
                    return

            self.responder(
                404,
                {"erro": "Categoria nao encontrada"}
            )

        elif caminho == "/top-categorias":
            self.responder(200, dados["dashboard"])

        elif caminho == "/resumo":
            self.responder(200, dados["resumo"])

        else:
            self.responder(
                404,
                {"erro": "Caminho nao encontrado"}
            )

    def metodo_nao_permitido(self):
        self.responder(
            405,
            {"erro": "Metodo nao permitido"}
        )

    do_POST = metodo_nao_permitido
    do_PUT = metodo_nao_permitido
    do_DELETE = metodo_nao_permitido
    do_PATCH = metodo_nao_permitido
    do_OPTIONS = metodo_nao_permitido
    do_HEAD = metodo_nao_permitido
    do_TRACE = metodo_nao_permitido
    do_CONNECT = metodo_nao_permitido


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    dados = carregar_dados(Path(args.input))

    servidor = ThreadingHTTPServer(
        ("0.0.0.0", args.port),
        APIHandler
    )

    servidor.dados = dados

    print(
        f"API disponivel na porta {args.port}",
        flush=True
    )

    try:
        servidor.serve_forever()

    except KeyboardInterrupt:
        pass

    finally:
        servidor.server_close()


if __name__ == "__main__":
    main()