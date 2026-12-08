# Registros de interações com Inteligência Artificial

**Aluno:** Carollini Godoy dos Santos Roque  
**RA:** 3925000  
**Projeto:** MercadoFacil  
**Ferramenta:** ChatGPT — OpenAI  
**Período:** 06 a 08 de dezembro de 2026

Este documento apresenta os resumos das interações realizadas com a ferramenta de inteligência artificial durante o desenvolvimento do projeto, contemplando orientações técnicas, esclarecimento de dúvidas, sugestões de implementação, exemplos de código, resolução de problemas e validação dos resultados.

Os registros não constituem transcrições literais das conversas.

## Interação 01 — Planejamento

**Etapa:** Planejamento do projeto.

**Solicitação resumida:** Auxílio na organização do planejamento da prova final de Big Data.

**Contribuição da IA:** Apoio na estruturação do problema de negócio, objetivos, fontes de dados, ferramentas, arquitetura, riscos e cronograma.

**Validação:** Conferência da estrutura do projeto e dos requisitos apresentados pelo professor.

## Interação 02 — Ambiente Docker

**Etapa:** Configuração do ambiente local.

**Solicitação resumida:** Esclarecimento de dúvidas sobre a configuração do ambiente de desenvolvimento.

**Contribuição da IA:** Suporte técnico na configuração do Dockerfile, das dependências e das versões do Python e Java necessárias para a execução do projeto.

**Validação:** Execução do ambiente Docker e confirmação das versões do Python, Java e PySpark.

## Interação 03 — MapReduce

**Etapa:** WordCount.

**Solicitação resumida:** Auxílio na compreensão do processamento de palavras e na identificação de problemas de execução.

**Contribuição da IA:** Orientações sobre o funcionamento do MapReduce, formatação dos arquivos e verificação dos resultados.

**Validação:** Execução com código de saída 0 e conferência das quebras de linha.

## Interação 04 — Streaming

**Etapa:** Processamento incremental de eventos.

**Solicitação resumida:** Esclarecimento de dúvidas sobre o processamento de arquivos JSONL.

**Contribuição da IA:** Orientações sobre leitura incremental, contagem de eventos e organização dos resultados.

**Validação:** Processamento de 60 eventos, sendo 14 add_to_cart, 6 purchase e 40 view.

## Interação 05 — NoSQL

**Etapa:** Armazenamento e processamento documental.

**Solicitação resumida:** Auxílio na compreensão da organização dos dados em documentos.

**Contribuição da IA:** Orientações sobre armazenamento documental, agregações e testes automatizados.

**Validação:** Execução dos testes automatizados, com dois testes aprovados.

## Interação 06 — Spark RDD e Spark SQL

**Etapa:** Processamento distribuído.

**Solicitação resumida:** Auxílio na compreensão das operações do Spark e na resolução de erros.

**Contribuição da IA:** Suporte técnico e sugestões de implementação para processamento distribuído e agregação da receita por categoria.

**Validação:** Conferência dos resultados de receita:

- Livros: R$ 885,52.
- Eletrônicos: R$ 679,58.
- Moda: R$ 251,16.

## Interação 07 — Machine Learning

**Etapa:** Aprendizado de máquina.

**Solicitação resumida:** Auxílio na compreensão do treinamento e da avaliação de modelos de classificação.

**Contribuição da IA:** Orientações técnicas e exemplos de implementação relacionados ao treinamento, à avaliação e à interpretação das métricas.

**Validação:** Acurácia observada de aproximadamente 94,44%.

## Interação 08 — Processamento de Linguagem Natural

**Etapa:** Análise de sentimentos.

**Solicitação resumida:** Esclarecimento de dúvidas sobre classificação de sentimentos em avaliações textuais.

**Contribuição da IA:** Suporte na aplicação de técnicas de processamento textual e classificação de sentimentos.

**Validação:** Foram observados 10 registros negativos, 3 neutros e 2 positivos.

## Interação 09 — Data Warehouse

**Etapa:** Modelagem dimensional.

**Solicitação resumida:** Auxílio na compreensão da organização dos dados para consultas analíticas.

**Contribuição da IA:** Orientações sobre tabelas fato, dimensões, relacionamentos e documentação SQL.

**Aproveitamento:** Organização dos arquivos relacionados ao modelo dimensional.

## Interação 10 — API e pipeline

**Etapa:** Integração dos estágios locais.

**Solicitação resumida:** Auxílio na integração dos componentes e na execução do pipeline.

**Contribuição da IA:** Suporte técnico, sugestões de implementação e orientações sobre comandos de execução e verificação dos estágios.

**Validação:** Processamento observado de 60 eventos pelo pipeline local.

## Interação 11 — Visualização

**Etapa:** Geração de gráficos.

**Solicitação resumida:** Auxílio na representação visual dos resultados obtidos.

**Contribuição da IA:** Apoio na implementação da visualização utilizando Matplotlib, incluindo a organização dos dados e dos caminhos dos arquivos.

**Validação:** Conferência da geração dos dois gráficos em formato PNG.

## Interação 12 — ETL em PySpark

**Etapa:** Processamento local e preparação para AWS Glue.

**Solicitação resumida:** Auxílio na estruturação do processamento ETL e das camadas de armazenamento.

**Contribuição da IA:** Orientações e sugestões de implementação relacionadas às camadas Raw, Silver, Gold e quarentena, incluindo validação dos dados, conversão de tipos, tratamento de duplicatas e agregações.

**Validação:** Execução local com 1.000 eventos na Silver, nenhum registro na quarentena e geração das duas tabelas Gold.

**Limitação:** A execução com cinco milhões de eventos na AWS não foi realizada.

## Interação 13 — Terraform

**Etapa:** Infraestrutura em nuvem.

**Solicitação resumida:** Auxílio na configuração e compreensão dos recursos de infraestrutura AWS.

**Contribuição da IA:** Suporte técnico e sugestões de configuração dos recursos S3, Glue Job, Glue Data Catalog e Glue Crawler.

**Revisão:** Conferência dos caminhos dos arquivos, configurações de segurança e organização da infraestrutura.

**Limitação:** O provisionamento efetivo na AWS não foi realizado.

## Interação 14 — Documentação técnica

**Etapa:** Documentação do projeto.

**Solicitação resumida:** Auxílio na organização e revisão da documentação técnica.

**Contribuição da IA:** Apoio na estruturação, redação e revisão dos seguintes documentos:

- planejamento.md
- DECISOES.md
- analise.md
- api.md
- modelo-dimensional.md
- visualizacao.md
- REGRAS