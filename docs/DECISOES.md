# Decisões técnicas

## WordCount

- **Problema:** identificar os termos mais frequentes nos títulos dos produtos da MercadoFacil.
- **Escolha:** implementação do modelo MapReduce em Python, com etapas de mapeamento, agrupamento e redução.
- **Alternativas consideradas:** utilização de collections.Counter ou Spark.
- **Por que a escolha:** permite demonstrar separadamente as etapas do MapReduce utilizando o arquivo de títulos da amostra.
- **Limitações e riscos:** o processamento mantém os dados em memória e não realiza análise semântica.
- **O que mudaria em outro cenário:** utilizaria Spark distribuído para volumes maiores.

## Stream

- **Problema:** contabilizar os eventos de visualização, adição ao carrinho e compra.
- **Escolha:** leitura incremental do JSONL, linha por linha, com contadores por tipo de evento.
- **Alternativas consideradas:** carregar todo o arquivo em um DataFrame.
- **Por que a escolha:** evita carregar todos os eventos simultaneamente na memória. O armazenamento dos contadores depende da quantidade de tipos de eventos, e não do número total de registros.
- **Limitações e riscos:** registros JSON inválidos podem interromper a execução.
- **O que mudaria em outro cenário:** utilizaria Kafka e Spark Structured Streaming para eventos recebidos continuamente.

## NoSQL

- **Problema:** representar o catálogo de produtos e consultar a quantidade de produtos por categoria.
- **Escolha:** modelo documental em Python, com documentos contendo identificador, categoria, marca, preço e título.
- **Alternativas consideradas:** banco relacional ou banco documental externo.
- **Por que a escolha:** o catálogo original utiliza JSON, permitindo representar os produtos como documentos sem depender de serviços externos.
- **Limitações e riscos:** os documentos são mantidos em memória e não possuem persistência independente.
- **O que mudaria em outro cenário:** utilizaria MongoDB com índices para consultas frequentes em um catálogo maior.

## RDD

- **Problema:** calcular a receita gerada por cada usuário.
- **Escolha:** PySpark RDD com filter, map, reduceByKey e sortByKey.
- **Alternativas consideradas:** processamento sequencial em Python ou Spark DataFrames.
- **Por que a escolha:** permite filtrar compras e distribuir a agregação por usuário. O uso de Decimal evita imprecisões comuns em cálculos monetários com ponto flutuante.
- **Limitações e riscos:** a coleta do resultado no processo principal pode consumir memória quando existem muitos usuários.
- **O que mudaria em outro cenário:** utilizaria saída distribuída e armazenamento particionado.

## SQL

- **Problema:** calcular a receita por categoria relacionando eventos de compra e produtos.
- **Escolha:** Spark SQL, leitura de Parquet, INNER JOIN pelo product_id e agregação por categoria.
- **Alternativas consideradas:** pandas ou operações de junção com RDD.
- **Por que a escolha:** o formato Parquet permite leitura colunar e o Spark SQL possibilita otimização das consultas. Na amostra, o resultado utilizado pelo DW apresentou receita de 885,52 para livros, 679,58 para eletrônicos e 251,16 para moda.
- **Limitações e riscos:** produtos sem correspondência no catálogo são excluídos pelo INNER JOIN.
- **O que mudaria em outro cenário:** avaliaria broadcast join quando o catálogo fosse suficientemente pequeno em relação aos eventos.

## ML

- **Problema:** prever a conversão dos consumidores da MercadoFacil.
- **Escolha:** DecisionTreeClassifier do Scikit-learn, utilizando price, price_ratio e user_bucket, com divisão de treinamento e teste de 70% e 30% e random_state igual a 42.
- **Alternativas consideradas:** regressão logística e Random Forest.
- **Por que a escolha:** a árvore permite representar relações não lineares entre as características. A semente fixa permite reproduzir o experimento. A variável event_type_idx não é utilizada para evitar vazamento de informação relacionada ao resultado.
- **Limitações e riscos:** possibilidade de sobreajuste e baixa representatividade da amostra.
- **O que mudaria em outro cenário:** utilizaria validação cruzada, ajuste de hiperparâmetros e métricas adicionais.

## NLP

- **Problema:** identificar sentimentos positivos, negativos e neutros nas avaliações dos consumidores.
- **Escolha:** classificação por léxico de palavras positivas e negativas, com contagem de tokens.
- **Alternativas consideradas:** modelos supervisionados ou modelos de linguagem.
- **Por que a escolha:** permite classificação determinística, sem treinamento adicional ou dependência de serviços externos.
- **Limitações e riscos:** dificuldade para interpretar sarcasmo, contexto, negações e palavras ausentes do vocabulário.
- **O que mudaria em outro cenário:** utilizaria um modelo treinado com avaliações em português e exemplos previamente classificados.

## DW

- **Problema:** identificar as categorias com maior contribuição para a receita.
- **Escolha:** classificação decrescente por receita, desempate por categoria e seleção das cinco primeiras posições.
- **Alternativas consideradas:** funções de janela do Spark SQL.
- **Por que a escolha:** a entrada já contém receitas agregadas por categoria, reduzindo o volume necessário para classificação. Na amostra, livros ocupou a primeira posição, seguida por eletrônicos e moda.
- **Limitações e riscos:** o ranking não representa outras dimensões, como período ou região.
- **O que mudaria em outro cenário:** utilizaria funções de janela para rankings por período e segmento.

## Visualização

- **Problema:** apresentar a participação percentual das categorias na receita do ranking.
- **Escolha:** cálculo percentual utilizando Decimal e geração de um CSV ordenado por rank.
- **Alternativas consideradas:** cálculo diretamente em uma ferramenta de BI.
- **Por que a escolha:** permite reutilizar os mesmos indicadores na API e nos gráficos. Na amostra, livros representa 48,76%, eletrônicos 37,42% e moda 13,83%.
- **Limitações e riscos:** os percentuais representam as categorias presentes no ranking. O arredondamento pode produzir uma soma ligeiramente diferente de 100%.
- **O que mudaria em outro cenário:** utilizaria um painel interativo com filtros temporais e por categoria.

## Pipeline integrado

- **Problema:** automatizar a execução dos estágios locais e consolidar os indicadores de negócio.
- **Escolha:** orquestração sequencial com subprocess.run, diretório temporário e geração de um resumo JSON.
- **Alternativas consideradas:** Apache Airflow ou execução manual dos estágios.
- **Por que a escolha:** reutiliza os programas individuais e seus contratos de entrada e saída, sem instalar um orquestrador adicional.
- **Limitações e riscos:** uma falha interrompe o pipeline e não existem mecanismos automáticos de recuperação.
- **O que mudaria em outro cenário:** utilizaria um orquestrador com monitoramento, tentativas automáticas e controle de dependências.

## API

- **Problema:** disponibilizar os indicadores processados para consulta por clientes HTTP.
- **Escolha:** ThreadingHTTPServer da biblioteca padrão do Python, com leitura dos arquivos na inicialização e respostas JSON.
- **Alternativas consideradas:** Flask e FastAPI.
- **Por que a escolha:** permite atender requisições concorrentes sem acrescentar dependências ao ambiente definido pelo professor. Os arquivos são carregados previamente, evitando leituras repetidas a cada requisição.
- **Limitações e riscos:** não possui autenticação, cache distribuído ou recursos avançados de produção. Os dados carregados não são atualizados automaticamente.
- **O que mudaria em outro cenário:** utilizaria FastAPI, banco de dados e mecanismos de autenticação e monitoramento.

## Nuvem (AWS)

As decisões referentes à infraestrutura, criação do bucket, camadas de armazenamento, validação Silver, tabelas Gold, workers e organização física dos dados serão complementadas durante a implementação e validação do ambiente AWS.