# API de consulta — MercadoFacil

## Objetivo

Disponibilizar os resultados do processamento Big Data por meio de um serviço HTTP local, permitindo consultas concorrentes sem dependência de serviços AWS.

## Tecnologia

A API utiliza Python 3.10 e ThreadingHTTPServer, da biblioteca padrão do Python.

Os arquivos de entrada são carregados durante a inicialização. O serviço realiza apenas consultas e não altera os arquivos.

## Execução

A API pode ser iniciada com:

```bash
./run.sh api --input entrega --port 8000
```

A porta padrão é 8000 e o servidor escuta no endereço 0.0.0.0.

## Endpoints

| Método | Caminho | Descrição |
|---|---|---|
| GET | /health | Verifica a disponibilidade do serviço |
| GET | /receita-por-categoria | Lista as receitas por categoria |
| GET | /receita-por-categoria/{categoria} | Consulta uma categoria específica |
| GET | /top-categorias | Retorna o ranking e a participação percentual |
| GET | /resumo | Retorna o resumo do pipeline integrado |

## Exemplos de requisição e resposta

### Disponibilidade

```bash
curl http://localhost:8000/health
```

```json
{"status": "ok"}
```

### Receita por categoria

```bash
curl http://localhost:8000/receita-por-categoria/livros
```

```json
{"category": "livros", "revenue": "885.52"}
```

### Ranking

```bash
curl http://localhost:8000/top-categorias
```

Exemplo de registro retornado:

```json
{
  "category": "livros",
  "pct_share": "48.76",
  "rank": 1,
  "revenue": "885.52"
}
```

### Resumo integrado

```bash
curl http://localhost:8000/resumo
```

Retorna o conteúdo do arquivo pipeline_summary.json.

## Tratamento de erros

- HTTP 200: consulta realizada com sucesso.
- HTTP 404: categoria ou caminho inexistente.
- HTTP 405: método HTTP não permitido.

Exemplo:

```json
{"erro": "Categoria nao encontrada"}
```

Todas as respostas utilizam JSON em UTF-8 com chaves ordenadas. Valores monetários e percentuais são representados como texto com duas casas decimais, enquanto a posição no ranking é representada como inteiro.

## Limitações

O serviço não possui autenticação e foi desenvolvido para execução local. A atualização dos dados requer a reinicialização do serviço.