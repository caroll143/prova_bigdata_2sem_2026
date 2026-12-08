# Registros de interações com Inteligência Artificial

**Aluno:** Carollini Godoy dos Santos Roque  
**RA:** 3925000  
**Projeto:** MercadoFacil  
**Ferramenta:** ChatGPT — OpenAI  
**Período:** 06 a 08 de dezembro de 2026

Os registros abaixo apresentam resumos das interações realizadas durante o desenvolvimento do projeto. Não constituem transcrições literais das conversas.

## Interação 01 — Planejamento

**Etapa:** Planejamento do projeto.

**Solicitação resumida:** Auxílio na elaboração do planejamento da prova final de Big Data.

**Contribuição da IA:** Fornecimento de textos sobre problema de negócio, objetivos, fontes de dados, ferramentas, arquitetura, riscos e cronograma. Também foi fornecido um diagrama da arquitetura.

**Aproveitamento:** Organização do documento planejamento.md.

**Validação:** Conferência da estrutura do projeto e dos requisitos apresentados pelo professor.

## Interação 02 — Ambiente Docker

**Etapa:** Configuração do ambiente local.

**Solicitação resumida:** Auxílio na configuração do Docker e das dependências necessárias.

**Contribuição da IA:** Orientações e fornecimento de código para configuração do Dockerfile, Python 3.10, JDK 17 e instalação das bibliotecas.

**Validação:** Execução do ambiente Docker e confirmação das versões do Python, Java e PySpark.

## Interação 03 — MapReduce

**Etapa:** WordCount.

**Solicitação resumida:** Auxílio na implementação e correção do processamento de palavras.

**Contribuição da IA:** Orientações de implementação, execução e correção da formatação dos arquivos.

**Validação:** Execução com código de saída 0 e conferência das quebras de linha.

## Interação 04 — Streaming

**Etapa:** Processamento incremental de eventos.

**Solicitação resumida:** Auxílio no processamento dos eventos do arquivo JSONL.

**Contribuição da IA:** Orientações sobre leitura incremental, contagem e geração dos resultados.

**Validação:** Processamento de 60 eventos, sendo 14 add_to_cart, 6 purchase e 40 view.

## Interação 05 — NoSQL

**Etapa:** Armazenamento e processamento documental.

**Solicitação resumida:** Auxílio na implementação e validação do estágio NoSQL.

**Contribuição da IA:** Orientações sobre organização dos documentos, agregação e testes.

**Validação:** Execução dos testes automatizados, com dois testes aprovados.

## Interação 06 — Spark RDD e Spark SQL

**Etapa:** Processamento distribuído.

**Solicitação resumida:** Auxílio na implementação dos estágios Spark e correção de erros.

**Contribuição da IA:** Fornecimento de sugestões e códigos relacionados ao processamento distribuído e à agregação da receita por categoria.

**Validação:** Conferência dos resultados de receita:

- Livros: R$ 885,52.
- Eletrônicos: R$ 679,58.
- Moda: R$ 251,16.

## Interação 07 — Machine Learning

**Etapa:** Aprendizado de máquina.

**Solicitação resumida:** Auxílio na implementação e avaliação do modelo de classificação.

**Contribuição da IA:** Orientações e código relacionados ao treinamento, avaliação e geração das métricas.

**Validação:** Acurácia observada de aproximadamente 94,44%.

## Interação 08 — Processamento de Linguagem Natural

**Etapa:** Análise de sentimentos.

**Solicitação resumida:** Auxílio na classificação dos sentimentos das avaliações.

**Contribuição da IA:** Orientações e código para processamento textual e classificação.

**Validação:** Foram observados 10 registros negativos, 3 neutros e 2 positivos.

## Interação 09 — Data Warehouse

**Etapa:** Modelagem dimensional.

**Solicitação resumida:** Auxílio na organização dos dados para consultas analíticas.

**Contribuição da IA:** Orientações e fornecimento de conteúdo relacionado à modelagem dimensional e à documentação SQL.

**Aproveitamento:** Desenvolvimento dos arquivos relacionados ao modelo dimensional.

## Interação 10 — API e pipeline

**Etapa:** Integração dos estágios locais.

**Solicitação resumida:** Auxílio na implementação da API e organização do pipeline.

**Contribuição da IA:** Fornecimento de orientações, códigos e comandos relacionados à execução dos estágios.

**Validação:** Processamento observado de 60 eventos pelo pipeline local.

## Interação 11 — Visualização

**Etapa:** Geração de gráficos.

**Solicitação resumida:** Geração dos gráficos de receita por categoria e distribuição de sentimentos.

**Contribuição da IA:** Fornecimento do código completo gerar_graficos.py utilizando Matplotlib.

**Correções:** Ajuste dos caminhos dos arquivos CSV para entrega/ e dos gráficos para docs/img/.

**Validação:** Conferência da existência dos dois arquivos PNG gerados.

## Interação 12 — ETL em PySpark

**Etapa:** Processamento local e preparação para AWS Glue.

**Solicitação resumida:** Implementação do ETL com as camadas Raw, Silver, Gold e quarentena.

**Contribuição da IA:** Fornecimento do código ETL, regras de validação, conversão dos tipos, tratamento de duplicatas e agregações.

**Validação:** Execução local com 1.000 eventos na Silver, nenhum registro na quarentena e geração das duas tabelas Gold.

A execução com cinco milhões de eventos na AWS não foi realizada.

## Interação 13 — Terraform

**Etapa:** Infraestrutura em nuvem.

**Solicitação resumida:** Auxílio na configuração da infraestrutura AWS utilizando Terraform.

**Contribuição da IA:** Fornecimento de configurações Terraform para S3, Glue Job, Glue Data Catalog e Glue Crawler.

**Correções:** Ajuste do diretório da infraestrutura, caminho do script ETL, bloqueio de acesso público e previsão de remoção do bucket.

**Limitação:** O provisionamento efetivo na AWS não foi realizado.

## Interação 14 — Documentação técnica

**Etapa:** Documentação do projeto.

**Solicitação resumida:** Elaboração e revisão dos documentos técnicos.

**Contribuição da IA:** Fornecimento de textos e orientações relacionados aos seguintes documentos:

- planejamento.md
- DECISOES.md
- analise.md
- api.md
- modelo-dimensional.md
- visualizacao.md
- REGRAS_SILVER.md
- nuvem.md

Também foram fornecidas estimativas ilustrativas de custos e dimensionamento da infraestrutura AWS.

## Interação 15 — Revisão final

**Etapa:** Conferência dos arquivos e documentação.

**Solicitação resumida:** Identificação de arquivos ausentes, caminhos incorretos e requisitos pendentes.

**Contribuição da IA:** Fornecimento de comandos PowerShell, orientações para correção dos arquivos e elaboração do relatório de utilização de IA.

**Correções:** Padronização do caminho quarentena, revisão do Terraform e identificação da ausência dos registros de conversas.

## Declaração de transparência

A utilização da inteligência artificial não se limitou à explicação de conceitos e à revisão de códigos. A ferramenta também forneceu códigos completos, configurações de infraestrutura, documentos e sugestões de implementação.

Essa utilização ultrapassou os limites de tutoria estabelecidos no enunciado da atividade e deve ser declarada de maneira transparente.

Os resultados apresentados como validados correspondem às execuções locais observadas. Não foram produzidas evidências fictícias de execução na AWS.

Os registros deste documento são resumos retrospectivos e devem ser acompanhados pelas conversas originais.