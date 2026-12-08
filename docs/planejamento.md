## Problema de negócio

A MercadoFacil é uma empresa de comércio eletrônico que
possui um grande volume de dados sobre seus produtos,
clientes e interações realizadas em sua plataforma.

Esses dados incluem visualizações de produtos, adições
ao carrinho, compras, preços, horários dos eventos e
avaliações dos consumidores.

A empresa precisa processar e analisar esses dados para
entender o comportamento dos clientes, identificar os
produtos mais procurados e vendidos e compreender a
satisfação dos consumidores por meio das avaliações.

Também pretende analisar a conversão de visualizações
e adições ao carrinho em compras, relacionando os eventos
por cliente, produto e ordem cronológica, quando possível.

Devido ao grande volume de informações, será necessário
utilizar ferramentas de Big Data para armazenar, processar
e consultar os dados de forma eficiente, auxiliando na
tomada de decisões e na melhoria das estratégias de vendas.

## Objetivos

O objetivo principal do projeto é desenvolver uma solução
de Big Data capaz de processar, organizar e analisar os
dados da MercadoFacil, transformando informações brutas
em dados úteis para a tomada de decisões.

Os objetivos específicos do projeto são:

- Implementar e executar os 11 estágios de processamento
  no ambiente local.
- Identificar, tratar e validar registros inválidos,
  garantindo maior qualidade e confiabilidade dos dados.
- Analisar a receita obtida pelas vendas e identificar
  os produtos com maior desempenho comercial.
- Analisar o comportamento dos consumidores e suas
  interações com os produtos.
- Desenvolver um modelo de Machine Learning para
  classificação de sentimentos das avaliações dos
  consumidores, utilizando a acurácia como métrica
  de avaliação.
- Criar pelo menos dois gráficos para facilitar a
  visualização e interpretação dos resultados.
- Processar grandes volumes de dados na AWS, considerando
  que o gerador possui um volume padrão de 5 milhões
  de eventos, permitindo ajustes conforme a necessidade.
- Organizar os dados nas camadas Raw, Silver e Gold.
- Disponibilizar pelo menos duas tabelas de negócio
  na camada Gold.
- Garantir que a API esteja disponível em até 30 segundos.
- Executar os testes locais utilizando Docker para
  validar o funcionamento da solução.

O cumprimento dos objetivos será verificado por meio
da execução dos 11 estágios, dos resultados dos testes,
da qualidade dos dados tratados, dos indicadores de
receita, da acurácia do modelo de classificação de
sentimentos, dos gráficos produzidos, da quantidade
de eventos processados, das tabelas geradas e do tempo
de disponibilização da API.

## Dados e fontes

Os dados utilizados no projeto foram fornecidos pelo
professor e representam informações simuladas de uma
empresa de comércio eletrônico chamada MercadoFacil.

O arquivo gerar_dados.py é responsável pela geração
dos dados utilizados no projeto. O gerador é determinístico
e utiliza a seed 42, permitindo a reprodução dos mesmos
dados quando executado com os mesmos parâmetros.

### Dados da amostra e dados em escala

Os dados da amostra possuem um volume reduzido e são
utilizados para desenvolver, testar e validar as etapas
do projeto no ambiente local.

Os dados em escala possuem um volume maior e são
utilizados para avaliar o processamento na AWS.
O gerador possui um volume padrão de 5 milhões de
eventos, que pode ser ajustado conforme a necessidade.

### Formatos dos dados

- JSON: formato de texto estruturado utilizado para
  representar objetos e conjuntos de informações.
- JSONL: formato em que cada linha contém um objeto
  JSON independente, facilitando o processamento
  de grandes volumes de registros.
- Parquet: formato de armazenamento colunar que
  permite compressão e consultas mais eficientes.
- TXT: formato de texto simples utilizado para
  armazenar informações textuais.

### Arquivos de dados

| Arquivo | Formato | Conteúdo | Finalidade |
|---|---|---|---|
| events.jsonl | JSONL | Eventos de visualização, adição ao carrinho e compra | Analisar o comportamento dos clientes e as vendas |
| events.parquet | Parquet | Dados dos eventos em formato colunar | Realizar processamento e consultas eficientes |
| products.json | JSON | Informações do catálogo de produtos | Consultar e identificar os produtos |
| products.parquet | Parquet | Dados dos produtos em formato colunar | Relacionar produtos e eventos |
| reviews.jsonl | JSONL | Avaliações e comentários dos consumidores | Analisar a satisfação e classificar sentimentos |
| titles.txt | TXT | Títulos dos produtos | Realizar operações de processamento textual |
| features.parquet | Parquet | Características utilizadas em Machine Learning | Treinar e avaliar modelos |

Os arquivos que representam os mesmos conjuntos de
dados em formatos diferentes não devem ser somados
como se fossem registros distintos, evitando
duplicidades nas análises.

### Qualidade dos dados

Na inspeção inicial dos registros da amostra de eventos,
foi possível observar a presença de identificadores,
tipos de eventos, preços e horários.

Nos registros apresentados até o momento, não foram
confirmados problemas de qualidade. Uma análise mais
completa será necessária para identificar registros
inválidos.

Entre os possíveis problemas estão:

- Registros duplicados.
- Campos vazios ou nulos.
- Preços negativos ou inválidos.
- Tipos de dados incorretos.
- Identificadores de produtos inexistentes.
- Tipos de eventos inválidos.
- Datas e horários inconsistentes.
- Avaliações com notas fora do intervalo permitido.
- Comentários vazios ou inconsistentes.

### Tratamento e quarentena

Os dados originais serão preservados na camada Raw.
Na camada Silver, serão realizadas operações de
validação, limpeza e padronização, conforme as regras
estabelecidas pelo professor.

Os registros rejeitados pelas regras de validação
serão encaminhados para uma área de quarentena.
Essa área permitirá preservar os registros inválidos
para investigação, identificação dos motivos da
rejeição e possíveis correções futuras, evitando
que comprometam os resultados das análises.

Os dados tratados serão utilizados para gerar as
informações de negócio na camada Gold.

As regras de limpeza da camada Silver não serão
aplicadas automaticamente aos 11 estágios locais.
Cada estágio deverá respeitar seu próprio contrato,
considerando as entradas, saídas, regras de
processamento e critérios de validação definidos
pelo professor.

## Ferramentas de Big Data

As tecnologias foram escolhidas considerando as
necessidades da MercadoFacil, o volume de dados,
os requisitos do professor e os contratos de cada
estágio de processamento.

### Python

Será utilizado o Python 3.10 como linguagem principal
para manipular, transformar, validar e analisar os
dados, além de implementar os estágios locais e
os modelos de Machine Learning.

### Docker

Será utilizado para criar um ambiente isolado,
padronizado e reproduzível, utilizando obrigatoriamente
Python 3.10 e JDK 17.

O ambiente conterá as dependências necessárias para
executar os 11 estágios locais e os testes automatizados,
evitando incompatibilidades entre computadores.

### MapReduce

Será utilizado o modelo de processamento MapReduce,
que divide o trabalho em operações de mapeamento
e redução.

Será aplicado na contagem de palavras dos títulos
dos produtos, conforme o contrato do estágio wordcount.

### Streaming

Será utilizada a técnica de processamento incremental,
realizando a leitura sequencial dos registros do
arquivo events.jsonl, linha por linha.

Os eventos serão processados conforme são recebidos,
sem carregar todo o arquivo na memória de uma única vez.

Essa abordagem permitirá simular um fluxo contínuo
de eventos e respeitar o contrato do estágio stream.

### NoSQL

Será utilizado o modelo de dados orientado a documentos
para representar o catálogo de produtos.

Cada produto será representado por um documento
contendo seus atributos, permitindo organizar e
consultar as informações sem depender de tabelas
relacionais.

Também serão realizadas consultas para contar os
produtos por categoria e operações de conversão
e reconstrução dos dados, respeitando o contrato
do estágio NoSQL.

### PySpark RDD

Será utilizado para realizar operações distribuídas
de baixo nível, como transformação, filtragem,
agrupamento e agregação dos registros.

Essa tecnologia permite dividir os dados em partições
e distribuir as operações de processamento.

### Spark SQL

Será utilizado para realizar consultas e transformações
sobre dados estruturados, utilizando DataFrames
e operações SQL.

Permitirá relacionar eventos e produtos, calcular
indicadores de vendas e analisar a receita da empresa,
conforme os contratos estabelecidos.

### Scikit-learn e Machine Learning

Será utilizada a biblioteca Scikit-learn para treinar
e avaliar o modelo de Machine Learning.

O algoritmo exigido será a árvore de decisão,
utilizando DecisionTreeClassifier(random_state=42).

As variáveis de entrada serão utilizadas na seguinte
ordem: price, price_ratio e user_bucket.

A variável que o modelo deverá prever será converteu.

Os dados serão divididos em 70% para treinamento
e 30% para testes, utilizando random_state=42
e shuffle=True.

O desempenho será avaliado pela acurácia, com o
resultado arredondado para quatro casas decimais
e armazenado no arquivo ml_metrics.json.

### NLP

O processamento de linguagem natural será utilizado
para analisar os textos das avaliações dos consumidores.

Essa técnica permitirá realizar a classificação de
sentimentos, contribuindo para compreender a
satisfação dos clientes com os produtos.

O processamento deverá respeitar as regras específicas
do estágio de NLP.

### Data Warehouse

Será utilizado como abordagem para organizar os
dados destinados às análises de negócio.

As informações consolidadas permitirão consultar
indicadores de receita, vendas e desempenho dos
produtos, auxiliando na tomada de decisões.

### Visualização de dados

Será utilizada a biblioteca Matplotlib para gerar
gráficos a partir dos resultados do processamento.

Serão produzidos pelo menos dois gráficos no formato
PNG, armazenados no diretório docs/img/.

Também será gerado o arquivo dashboard_dataset.csv,
conforme o contrato do estágio de visualização.

Os gráficos permitirão interpretar os indicadores
de negócio de maneira mais clara.

### API HTTP

Será utilizada para disponibilizar os resultados
do processamento por meio de requisições HTTP.

A API permitirá que outras aplicações consultem
as informações produzidas pelo projeto e deverá
estar disponível em até 30 segundos.

### Terraform

Será utilizado para definir e provisionar os recursos
da AWS por meio de infraestrutura como código.

Sua utilização permitirá criar uma infraestrutura
padronizada, reproduzível e versionada, facilitando
a criação e a remoção dos recursos utilizados.

### Ambiente AWS Academy Learner Lab

O processamento em nuvem será realizado no ambiente
AWS Academy Learner Lab, utilizando a região us-east-1.

Serão respeitadas as restrições de permissões do
ambiente acadêmico, utilizando a LabRole existente
nos serviços que necessitarem de uma função IAM.

Não serão criadas novas funções IAM nem alteradas
as permissões da LabRole.

Também serão considerados os limites de recursos,
o orçamento disponível e a validade das credenciais
temporárias do laboratório.

### Amazon S3

Será utilizado para armazenar os arquivos de dados
na AWS, organizando as informações nas camadas
Raw, Silver e Gold.

Também será utilizado para armazenar os registros
rejeitados na área de quarentena.

Essa tecnologia permite armazenar grandes volumes
de dados em diferentes formatos sem a necessidade
de manter servidores de armazenamento próprios.

### AWS Glue

Será utilizado para executar processos de ETL,
realizando a extração, transformação e carregamento
dos dados.

Será responsável pelo processamento em escala,
incluindo a validação dos registros, a transformação
dos dados da camada Raw para Silver e a geração
das informações de negócio na camada Gold.

### AWS Glue Crawler

Será utilizado para identificar a estrutura dos
arquivos armazenados no Amazon S3 e registrar
seus metadados no AWS Glue Data Catalog.

Isso permitirá disponibilizar as tabelas para
consultas no Amazon Athena.

### Amazon Athena

Será utilizado para realizar consultas SQL diretamente
sobre os dados armazenados no Amazon S3.

Permitirá consultar as tabelas de negócio da camada
Gold, validar os resultados do processamento e
analisar indicadores sem a necessidade de manter
um servidor de banco de dados dedicado.

### Pytest e Hypothesis

O Pytest será utilizado para executar testes
automatizados e verificar se os resultados dos
estágios correspondem aos contratos definidos
pelo professor.

O Hypothesis será utilizado para realizar testes
baseados em propriedades, gerando diferentes
entradas que possam revelar falhas no processamento.

Os testes serão executados no ambiente Docker.

### Git e GitHub

O Git será utilizado para controlar as versões
dos arquivos, registrar alterações e acompanhar
a evolução do projeto.

O GitHub será utilizado para armazenar o repositório
remoto e realizar a entrega conforme as orientações
do professor, por meio de um Pull Request.

### Justificativa geral

A combinação dessas tecnologias permitirá desenvolver
e validar o processamento no ambiente local antes
de executar o processamento em grande escala na AWS.

Cada ferramenta será utilizada de acordo com sua
finalidade, respeitando os contratos dos estágios
locais, as regras das camadas de dados e as
restrições do ambiente AWS Academy Learner Lab.

## Arquitetura

![Arquitetura do projeto MercadoFacil](img/arquitetura.png)

A arquitetura do projeto MercadoFacil será dividida
em três áreas principais: fonte de dados, ambiente
local e ambiente AWS.

### Origem e geração dos dados

Os dados fornecidos pelo professor representam
informações simuladas da MercadoFacil.

O arquivo gerar_dados.py será utilizado para gerar
os dados de forma determinística, utilizando a
seed 42 para garantir a reprodutibilidade.

Os dados da amostra serão utilizados no ambiente
local, enquanto os dados em escala serão utilizados
na AWS, considerando o volume padrão ajustável
de 5 milhões de eventos.

### Ambiente local

O ambiente local será executado utilizando Docker,
com Python 3.10 e JDK 17, garantindo o isolamento
e a padronização das dependências.

Serão executados os 11 estágios de processamento,
envolvendo técnicas de manipulação, transformação,
análise de dados, Machine Learning, NLP,
visualização e disponibilização dos resultados.

Cada estágio deverá respeitar seu próprio contrato,
sem aplicar automaticamente as regras de limpeza
da camada Silver.

Os resultados serão disponibilizados por meio de
arquivos, gráficos e uma API HTTP.

A validação será realizada utilizando Pytest e
Hypothesis dentro do ambiente Docker.

O estágio pipeline será responsável por integrar
a execução dos estágios locais, organizando o
processamento conforme os contratos definidos
pelo professor.

O job Glue também será executado e validado
localmente antes da execução na AWS.

### Ambiente AWS

A infraestrutura será provisionada utilizando
Terraform no AWS Academy Learner Lab, na região
us-east-1, respeitando as permissões da LabRole
e os limites do ambiente acadêmico.

O Amazon S3 será utilizado para armazenar os
dados, enquanto o AWS Glue será responsável
pelos processos de ETL em grande escala.

### Fluxo entre as camadas de dados

- Raw: receberá os dados originais, preservando
  seu conteúdo antes das transformações.

- Silver: receberá os dados processados pelo
  AWS Glue após as etapas de validação, limpeza
  e padronização, conforme as regras estabelecidas.

- Gold: receberá os dados consolidados e agregados,
  disponibilizando pelo menos duas tabelas de
  negócio para análise dos resultados.

O fluxo de processamento seguirá a sequência
Raw, Silver e Gold, permitindo separar os dados
originais dos dados tratados e das informações
destinadas às análises de negócio.

### Tratamento dos registros rejeitados

Os registros que não atenderem às regras de
validação da camada Silver serão encaminhados
para uma área de quarentena no Amazon S3.

A quarentena permitirá preservar os registros
rejeitados para investigação dos problemas,
evitando que dados inválidos comprometam os
indicadores e os resultados da camada Gold.

### Catalogação e consulta dos resultados

O AWS Glue Crawler será utilizado para identificar
a estrutura dos dados armazenados no Amazon S3
e registrar seus metadados no AWS Glue Data Catalog.

Após a catalogação, o Amazon Athena permitirá
realizar consultas SQL sobre os dados armazenados
no S3, utilizando os metadados do catálogo.

As consultas serão utilizadas para validar as
tabelas de negócio e analisar indicadores de
vendas, receita e desempenho dos produtos.

### Justificativa da separação dos ambientes

A separação entre o ambiente local e o ambiente
AWS permitirá desenvolver e testar as soluções
com um volume reduzido de dados antes de realizar
o processamento em grande escala.

O ambiente local facilitará a identificação e
correção de erros, sem gerar custos com recursos
em nuvem.

O ambiente AWS permitirá trabalhar com grandes
volumes de dados e utilizar serviços de
armazenamento, processamento e consulta.

Essa separação contribuirá para reduzir custos,
evitar desperdício de recursos e aumentar a
confiabilidade da solução.

## Riscos

Durante o desenvolvimento do projeto, poderão ocorrer
problemas relacionados à qualidade dos dados, ao
processamento local, à infraestrutura em nuvem e
à integração entre as ferramentas.

Para reduzir esses riscos, serão adotadas medidas
preventivas durante todas as etapas do projeto.

| Risco | Possível consequência | Medida preventiva |
|---|---|---|
| Registros inválidos ou duplicados | Resultados incorretos nas análises | Validar os registros conforme as regras de cada estágio |
| Incompatibilidade de versões | Falhas na execução dos programas | Utilizar Docker com Python 3.10 e JDK 17 |
| Falta de memória no processamento | Interrupção ou lentidão na execução | Utilizar processamento incremental e distribuído |
| Descumprimento dos contratos dos estágios | Falhas nos testes automatizados | Conferir os requisitos individuais e executar os testes |
| Baixa acurácia do modelo | Previsões pouco confiáveis | Conferir as variáveis de entrada e a divisão dos dados de treinamento e teste |
| Falhas na classificação de sentimentos | Interpretação incorreta das avaliações | Validar o processamento textual conforme o contrato de NLP |
| Problemas com as credenciais AWS | Impossibilidade de acessar os serviços | Verificar a validade das credenciais temporárias do Learner Lab |
| Restrições da LabRole | Falhas no provisionamento da infraestrutura | Respeitar as permissões existentes e não criar novas funções IAM |
| Custos excessivos na AWS | Consumo do orçamento do laboratório | Monitorar os recursos e removê-los após a utilização |
| Erros no Terraform | Falhas na criação da infraestrutura | Executar terraform validate e terraform plan antes do apply |
| Falhas no AWS Glue | Interrupção do processamento ETL | Verificar os logs, os esquemas e os caminhos dos arquivos |
| Falhas na catalogação dos dados | Tabelas indisponíveis no Athena | Conferir a execução do Crawler e os metadados do catálogo |
| Demora na inicialização da API | Descumprimento do limite de 30 segundos | Testar e medir o tempo de disponibilização da API |
| Perda de arquivos ou alterações | Perda de parte do desenvolvimento | Realizar commits frequentes e utilizar o GitHub |
| Exposição de credenciais | Comprometimento da segurança | Não incluir credenciais ou informações sensíveis no repositório |

Os testes serão realizados inicialmente com os dados
da amostra, permitindo identificar e corrigir erros
antes do processamento em grande escala na AWS.

Os registros rejeitados na camada Silver serão
encaminhados para a quarentena, conforme as regras
estabelecidas pelo professor.

Cada estágio local será validado individualmente,
respeitando seu próprio contrato de processamento.

Os riscos apresentados representam possíveis
dificuldades durante o desenvolvimento, não sendo
necessariamente problemas já identificados.

## Cronograma

O desenvolvimento do projeto será realizado em etapas,
começando pelo planejamento, seguido pela implementação
local, validação, processamento em nuvem e entrega final.

### Estimativa inicial do projeto

| Etapa | Atividade | Tempo estimado |
|---|---|---|
| 1 | Elaboração e revisão do planejamento | 2 horas |
| 2 | Configuração do Docker e dependências | 1 hora |
| 3 | Implementação de MapReduce, Streaming e NoSQL | 2 horas |
| 4 | Implementação de PySpark RDD e Spark SQL | 2 horas |
| 5 | Implementação de Machine Learning e NLP | 2 horas |
| 6 | Implementação do Data Warehouse | 1 hora |
| 7 | Visualização de dados e implementação da API | 2 horas |
| 8 | Implementação do estágio pipeline integrado | 1 hora |
| 9 | Testes locais e correção de erros | 2 horas |
| 10 | Implementação e execução local do job Glue | 1 hora |
| 11 | Configuração do Learner Lab e Terraform | 1 hora |
| 12 | Geração e envio dos dados em escala ao S3 | 1 hora |
| 13 | Execução dos processos ETL na AWS | 2 horas |
| 14 | Catalogação e consultas no Athena | 1 hora |
| 15 | Validação dos resultados e coleta de evidências | 1 hora |
| 16 | Remoção dos recursos AWS | 30 minutos |
| 17 | Elaboração dos documentos obrigatórios e relatório de uso de IA | 1 hora |
| 18 | Revisão e entrega final | 1 hora |

**Tempo total estimado: 24 horas e 30 minutos.**

O cronograma representa uma estimativa inicial de
desenvolvimento, podendo ser ajustado conforme o
tempo disponível e as dificuldades encontradas.

O planejamento será finalizado e registrado no Git
antes do início da implementação.

Serão realizados commits ao longo do desenvolvimento
para demonstrar a evolução de cada etapa.

O estágio pipeline será responsável por integrar
as etapas locais conforme seu contrato.

O job Glue será implementado, executado e validado
localmente antes da execução na AWS, permitindo
comprovar seu funcionamento independentemente
do processamento em nuvem.

As atividades na AWS serão organizadas considerando
que cada sessão do AWS Academy Learner Lab possui
duração aproximada de quatro horas.

Também serão elaborados os documentos obrigatórios,
o relatório de uso de inteligência artificial e
as evidências de execução solicitadas pelo professor.

O prazo oficial de entrega do projeto é dia
09/12/2026, às 19h. Entretanto, devido à minha
disponibilidade, pretendo finalizar todas as
atividades até o dia 08/12/2026, às 18h.

As atividades serão priorizadas conforme os
critérios de avaliação, buscando cumprir todos
os requisitos dentro do tempo disponível.