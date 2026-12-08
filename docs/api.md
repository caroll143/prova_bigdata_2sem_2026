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

Testes de desempenho da API
No dia 08/12/2026, foram realizados testes de desempenho da API em ambiente local, utilizando Docker, com o objetivo de avaliar o tempo de inicialização do servidor, sua disponibilidade e seu comportamento diante de requisições simultâneas.

O servidor apresentou um tempo de inicialização de 2,94 segundos, e a primeira resposta HTTP 200 foi recebida aproximadamente 3,74 segundos após o início do container. Esse resultado atende ao requisito do projeto de disponibilizar a API em até 30 segundos.

Para avaliar o comportamento da API sob concorrência, foram realizadas 20 requisições utilizando até 10 threads concorrentes. Todas as requisições retornaram o código HTTP 200, sem apresentar falhas, com um tempo total de execução de 1,045 segundos.

Os resultados demonstram que a API apresentou um desempenho satisfatório nas condições testadas. Entretanto, o teste de concorrência foi realizado somente no endpoint /health, que possui baixa complexidade de processamento. Portanto, não é possível garantir o mesmo desempenho em endpoints que realizam consultas ou processamento de dados.

Como melhoria futura, recomenda-se realizar testes com um volume maior de requisições e diferentes endpoints, permitindo uma avaliação mais completa do desempenho e da escalabilidade da aplicação.

Evidência do teste realizado:
![Teste de desempenho da API](img/teste_desempenho_api.png)

### Testes automatizados da API

No dia 08/12/2026, foram realizados testes automatizados da API utilizando pytest em ambiente local com Docker, Python 3.10.22 e pytest 8.2.2.

O objetivo foi verificar o funcionamento das rotas, a consistência das respostas, o tratamento de erros e o comportamento da API diante de requisições simultâneas.

| Teste | Resultado esperado | Resultado obtido |
|---|---|---|
| GET /health | HTTP 200 e status ok | Aprovado |
| GET /receita-por-categoria | HTTP 200 e lista ordenada | Aprovado |
| GET /receita-por-categoria/livros | HTTP 200 e receita de 885.52 | Aprovado |
| Categoria inexistente | HTTP 404 e mensagem de erro | Aprovado |
| GET /top-categorias | HTTP 200 e ranking ordenado | Aprovado |
| GET /resumo | HTTP 200 e resumo do pipeline | Aprovado |
| Caminho inexistente | HTTP 404 | Aprovado |
| POST /health | HTTP 405 | Aprovado |
| Requisições concorrentes | Todas retornando HTTP 200 | Aprovado |

#### Resultados obtidos

- Total de testes executados: 9.
- Testes aprovados: 9.
- Testes reprovados: 0.
- Taxa de sucesso: 100%.
- Tempo total de execução: 2,71 segundos.
- Ambiente de execução: Docker local.
- Requisições concorrentes: 20, utilizando até 10 threads.

Durante a primeira execução, oito testes foram aprovados e um apresentou falha devido ao caminho incorreto do arquivo pipeline_summary.json. Após corrigir o caminho no arquivo de testes, todos os nove casos foram aprovados, sem necessidade de alterar a implementação da API.

Os resultados demonstram que a API apresentou o comportamento esperado nos cenários avaliados, incluindo o tratamento de erros e a execução de requisições concorrentes.

Como limitação, os testes foram realizados em ambiente local e a concorrência foi avaliada somente no endpoint /health. Portanto, os resultados não comprovam o desempenho da aplicação em ambiente de produção ou com grandes volumes de dados.

#### Evidência da execução

![Testes automatizados da API](../aws-lab/evidencias/03_testes_api.png)