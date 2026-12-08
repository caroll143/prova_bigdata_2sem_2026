
import json
import subprocess
import sys
import time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from concurrent.futures import ThreadPoolExecutor

import pytest


ROOT = Path(__file__).resolve().parents[1]
PORT = 8001
BASE_URL = f"http://127.0.0.1:{PORT}"


def requisicao(caminho, metodo="GET"):
    request = Request(
        BASE_URL + caminho,
        method=metodo
    )

    try:
        with urlopen(request, timeout=10) as resposta:
            return resposta.status, json.loads(
                resposta.read().decode("utf-8")
            )

    except HTTPError as erro:
        return erro.code, json.loads(
            erro.read().decode("utf-8")
        )


@pytest.fixture(scope="session", autouse=True)
def iniciar_api():
    processo = subprocess.Popen(
        [
            sys.executable,
            str(ROOT / "src" / "api.py"),
            "--input", str(ROOT / "entrega"),
            "--port", str(PORT)
        ],
        cwd=ROOT
    )

    try:
        inicio = time.monotonic()

        while time.monotonic() - inicio < 30:
            if processo.poll() is not None:
                pytest.fail("A API encerrou inesperadamente.")

            try:
                status, dados = requisicao("/health")

                if status == 200 and dados["status"] == "ok":
                    break

            except (URLError, TimeoutError):
                time.sleep(0.2)

        else:
            pytest.fail("A API nao iniciou em ate 30 segundos.")

        yield

    finally:
        if processo.poll() is None:
            processo.terminate()

            try:
                processo.wait(timeout=5)
            except subprocess.TimeoutExpired:
                processo.kill()
                processo.wait()


def test_health():
    status, dados = requisicao("/health")

    assert status == 200
    assert dados["status"] == "ok"


def test_receita_por_categoria():
    status, dados = requisicao("/receita-por-categoria")

    assert status == 200
    assert isinstance(dados, list)
    assert len(dados) > 0

    categorias = [item["category"] for item in dados]

    assert categorias == sorted(categorias)


def test_receita_livros():
    status, dados = requisicao(
        "/receita-por-categoria/livros"
    )

    assert status == 200
    assert dados["category"] == "livros"
    assert dados["revenue"] == "885.52"


def test_categoria_inexistente():
    status, dados = requisicao(
        "/receita-por-categoria/inexistente"
    )

    assert status == 404
    assert dados["erro"] == "Categoria nao encontrada"


def test_top_categorias():
    status, dados = requisicao("/top-categorias")

    assert status == 200
    assert isinstance(dados, list)
    assert len(dados) > 0

    ranking = [item["rank"] for item in dados]

    assert ranking == sorted(ranking)


def test_resumo():
    status, dados = requisicao("/resumo")

    assert status == 200
    assert isinstance(dados, dict)
    assert len(dados) > 0

    with open(
        ROOT / "entrega" / "pipeline_summary.json",
        encoding="utf-8"
    ) as arquivo:
        esperado = json.load(arquivo)

    assert dados == esperado


def test_caminho_inexistente():
    status, dados = requisicao("/caminho-inexistente")

    assert status == 404
    assert dados["erro"] == "Caminho nao encontrado"


def test_metodo_nao_permitido():
    status, dados = requisicao("/health", "POST")

    assert status == 405
    assert dados["erro"] == "Metodo nao permitido"


def test_requisicoes_concorrentes():
    with ThreadPoolExecutor(max_workers=10) as executor:
        resultados = list(
            executor.map(
                requisicao,
                ["/health"] * 20
            )
        )

    assert len(resultados) == 20

    for status, dados in resultados:
        assert status == 200
        assert dados["status"] == "ok"

### Testes automatizados da API

No dia 08/12/2026, foram realizados testes automatizados da API utilizando pytest em ambiente local com Docker e Python 3.10.22.

O objetivo foi verificar o funcionamento dos endpoints, a consistência das respostas, o tratamento de erros e o comportamento diante de requisições concorrentes.

| Teste | Resultado |
|---|---|
| GET /health | Aprovado |
| GET /receita-por-categoria | Aprovado |
| GET /receita-por-categoria/livros | Aprovado |
| Categoria inexistente | Aprovado |
| GET /top-categorias | Aprovado |
| GET /resumo | Aprovado |
| Caminho inexistente | Aprovado |
| POST /health | Aprovado |
| Requisições concorrentes | Aprovado |

Foram executados nove testes, todos aprovados, com uma taxa de sucesso de 100% e tempo total de execução de 2,71 segundos.

Durante a primeira execução, foi identificado um erro no caminho do arquivo pipeline_summary.json. Após a correção do caminho no código de testes, todos os casos foram executados com sucesso, sem necessidade de modificar a implementação da API.

Os resultados demonstram que a API apresentou o comportamento esperado nos cenários avaliados, incluindo o retorno correto dos códigos HTTP 200, 404 e 405.

Como limitação, os testes foram realizados em ambiente local, e a validação de concorrência foi restrita ao endpoint /health. Portanto, os resultados não garantem o mesmo desempenho em ambiente de produção ou com grandes volumes de dados.

**Evidência:**

![Testes automatizados da API](evidencias/03_testes_api.png)