# Implementação em nuvem — MercadoFacil

## 1. Objetivo

A implementação em nuvem do projeto MercadoFacil tem como
objetivo processar grandes volumes de eventos de comércio
eletrônico utilizando os serviços da AWS.

A arquitetura foi planejada para processar aproximadamente
cinco milhões de eventos, utilizando as camadas Raw, Silver
e Gold, além de uma área de quarentena para registros inválidos.

## 2. Arquitetura e serviços utilizados

- Amazon S3: armazenamento dos dados e do script ETL.
- AWS Glue Job: processamento distribuído utilizando PySpark.
- AWS Glue Data Catalog: armazenamento dos metadados.
- AWS Glue Crawler: catalogação das tabelas Gold.
- Amazon Athena: consultas analíticas.
- Terraform: definição e provisionamento da infraestrutura.
- AWS CLI: gerenciamento do bucket S3.

A região escolhida foi us-east-1.

O fluxo de processamento previsto é:

Raw → ETL PySpark → Silver → Gold → Glue Catalog → Athena

Os registros inválidos são encaminhados para a quarentena.

## 3. Estrutura do projeto

```text
aws-lab/
├── evidencias/
├── infra/
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
├── job/
│   └── etl.py
├── REGRAS_SILVER.md
└── nuvem.md
```

## 4. Pré-requisitos

- Terraform instalado.
- AWS CLI instalada.
- Sessão ativa no AWS Academy Learner Lab.
- Credenciais temporárias válidas.
- ARN da LabRole existente.
- Script ETL implementado.
- Dados de entrada gerados.

## 5. Configuração das credenciais

Iniciar o AWS Academy Learner Lab e configurar as
credenciais temporárias disponibilizadas pelo ambiente.

Validar a autenticação:

```powershell
aws sts get-caller-identity
```

Consultar o ARN da LabRole:

```powershell
aws iam get-role --role-name LabRole --query "Role.Arn" --output text
```

Caso a consulta não seja permitida, obter o ARN pelo
console da AWS.

As credenciais temporárias não devem ser armazenadas
no repositório Git.

## 6. Configuração do Terraform

A partir da raiz do projeto, acessar o diretório:

```powershell
cd aws-lab/infra
```

Criar ou configurar o arquivo terraform.tfvars:

```powershell
code terraform.tfvars
```

Preencher as variáveis:

```hcl
bucket_name  = "mercadofacil-3925000"
lab_role_arn = "arn:aws:iam::ID_DA_CONTA:role/LabRole"
```

O nome do bucket deve ser globalmente exclusivo.
O ARN deve ser substituído pelo valor real da LabRole.

A versão definida para o provider AWS é 5.31.0.

Inicializar e validar a configuração:

```powershell
terraform init
terraform fmt
terraform validate
terraform plan
```

Provisionar a infraestrutura:

```powershell
terraform apply
```

Consultar as saídas:

```powershell
terraform output
```

Esses comandos constituem o roteiro de reprodução
da infraestrutura e não representam comprovação de
provisionamento na AWS.

## 7. Justificativa da alternativa ao bucket nativo

O gerenciamento do bucket S3 foi planejado utilizando
o recurso terraform_data, associado a provisionadores
local-exec e comandos da AWS CLI.

Essa alternativa considera possíveis restrições de
permissões do ambiente AWS Academy Learner Lab relacionadas
às operações realizadas pelo recurso aws_s3_bucket.

A criação do bucket utiliza:

```powershell
aws s3 mb s3://NOME_DO_BUCKET --region us-east-1
```

O bloqueio de acesso público deve ser configurado com:

```powershell
aws s3api put-public-access-block --bucket NOME_DO_BUCKET --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true --region us-east-1
```

A remoção deve utilizar um provisionador local-exec
com when = destroy, referenciando self.input.

O comando previsto para remoção é:

```powershell
aws s3 rb s3://NOME_DO_BUCKET --force --region us-east-1
```

Essa abordagem permite integrar operações da AWS CLI
ao fluxo do Terraform, embora não ofereça o mesmo
controle de estado e detecção de alterações de um
recurso S3 nativo.

A presença das configurações de bloqueio público e
destruição deve ser confirmada no main.tf.

A efetividade dessas operações ainda não foi validada
na AWS.

## 8. Permissões necessárias

A infraestrutura utiliza a LabRole existente no
AWS Academy Learner Lab, sem criar novas roles IAM.

A LabRole necessita de permissões para:

- Listar objetos no bucket S3.
- Ler os arquivos da camada Raw.
- Ler o script ETL.
- Gravar objetos nas camadas Silver e Gold.
- Gravar registros rejeitados na quarentena.
- Excluir objetos durante operações de sobrescrita.
- Utilizar o diretório temporário do Glue.
- Criar e atualizar tabelas no Glue Data Catalog.
- Registrar logs no Amazon CloudWatch.

A identidade utilizada pelo Terraform também necessita
de permissões para:

- Criar e remover buckets S3.
- Configurar o bloqueio de acesso público.
- Enviar arquivos para o S3.
- Criar e remover recursos do AWS Glue.
- Associar a LabRole aos serviços utilizando iam:PassRole.

A LabRole deve permitir que o serviço AWS Glue assuma
a role por meio de sua política de confiança.

As permissões efetivamente disponíveis dependem das
políticas estabelecidas pelo AWS Academy Learner Lab.

## 9. Organização dos dados no S3

A estrutura prevista para o bucket é:

```text
s3://NOME_DO_BUCKET/
├── raw/
│   ├── events.jsonl
│   └── products.json
├── silver/
│   └── events/
├── gold/
│   ├── receita_por_categoria/
│   └── eventos_por_tipo/
├── quarentena/
├── scripts/
│   └── etl.py
└── temp/
```

A camada Raw mantém os dados originais.

A camada Silver contém os registros válidos,
convertidos para os tipos definidos no ETL.

A camada Gold contém as tabelas agregadas de negócio.

A quarentena armazena os registros rejeitados e seus
respectivos motivos de rejeição.

As camadas Silver, Gold e quarentena utilizam
o formato Parquet.

## 10. Envio dos dados

Após gerar os dados em escala, enviar os arquivos
para a camada Raw.

Dentro do diretório aws-lab/infra, obter o nome
do bucket:

```powershell
$bucket = terraform output -raw bucket_name
```

Enviar os arquivos:

```powershell
aws s3 cp CAMINHO/events.jsonl "s3://$bucket/raw/events.jsonl"
aws s3 cp CAMINHO/products.json "s3://$bucket/raw/products.json"
```

Substituir CAMINHO pelo diretório real de saída
do gerador de dados.

Conferir os arquivos enviados:

```powershell
aws s3 ls "s3://$bucket/raw/"
```

## 11. Execução do Glue Job

Obter o nome do Glue Job:

```powershell
$job = terraform output -raw glue_job_name
```

Iniciar o processamento:

```powershell
aws glue start-job-run --job-name $job --region us-east-1
```

Consultar o histórico:

```powershell
aws glue get-job-runs --job-name $job --region us-east-1
```

Após a conclusão bem-sucedida, verificar os arquivos
gerados:

```powershell
aws s3 ls "s3://$bucket/silver/" --recursive
aws s3 ls "s3://$bucket/gold/" --recursive
aws s3 ls "s3://$bucket/quarentena/" --recursive
```

## 12. Catalogação das tabelas Gold

Obter o nome do Crawler:

```powershell
$crawler = terraform output -raw crawler_name
```

Executar o Crawler:

```powershell
aws glue start-crawler --name $crawler --region us-east-1
```

Consultar seu estado:

```powershell
aws glue get-crawler --name $crawler --region us-east-1
```

Após a conclusão, verificar as tabelas registradas
no Glue Data Catalog.

```powershell
$database = terraform output -raw database_name

aws glue get-tables --database-name $database --region us-east-1
```

## 13. Consultas no Athena

Após a catalogação, as tabelas Gold poderão ser
consultadas utilizando o Amazon Athena.

Receita por categoria:

```sql
SELECT *
FROM mercadofacil_3925000.receita_por_categoria
ORDER BY revenue DESC;
```

Quantidade de eventos por tipo:

```sql
SELECT *
FROM mercadofacil_3925000.eventos_por_tipo
ORDER BY count DESC;
```

Os nomes das tabelas devem ser confirmados após
a execução do Crawler.

O Athena necessita de um local de armazenamento
configurado para os resultados das consultas.

## 14. Dimensionamento da infraestrutura

A infraestrutura foi planejada para processar
aproximadamente cinco milhões de eventos.

| Recurso | Configuração prevista |
|---|---|
| Região | us-east-1 |
| Bucket S3 | 1 |
| Versão do Glue | 4.0 |
| Tipo de worker | G.1X |
| Quantidade de workers | 2 |
| Capacidade total | 2 DPUs |
| Timeout do Glue Job | 30 minutos |
| Banco de dados Glue Catalog | 1 |
| Glue Crawler | 1 |
| Tabelas Gold | 2 |
| Formato de armazenamento | Parquet |

A utilização inicial de dois workers G.1X busca
equilibrar capacidade de processamento e custos.

Cada worker G.1X corresponde a uma DPU, com
4 vCPUs e 16 GB de memória.

A capacidade total prevista corresponde a
8 vCPUs e 32 GB de memória distribuída entre
os workers.

Caso o processamento apresente limitações de
memória ou desempenho, a quantidade de workers
poderá ser ajustada.

O dimensionamento representa uma configuração
inicial e ainda não foi validado com o volume
completo de cinco milhões de eventos na AWS.

## 15. Estimativa de custos

A estimativa considera um cenário ilustrativo
de utilização dos serviços na região us-east-1.

| Serviço | Utilização estimada | Custo aproximado |
|---|---|---:|
| Amazon S3 | 5 GB durante um mês | US$ 0,115 |
| AWS Glue Job | 2 DPUs durante 30 minutos | US$ 0,440 |
| Glue Crawler | 2 DPUs durante 10 minutos | US$ 0,147 |
| Amazon Athena | 1 GB consultado | US$ 0,005 |
| Total estimado | Cenário ilustrativo | US$ 0,707 |

O custo total estimado, arredondado, é de
aproximadamente US$ 0,71.

### Memória de cálculo

Amazon S3:

5 GB × US$ 0,023 = US$ 0,115

AWS Glue Job:

2 DPUs × 0,5 hora × US$ 0,44 = US$ 0,44

Glue Crawler:

2 DPUs × (10/60) hora × US$ 0,44 = US$ 0,147

Amazon Athena:

1 GB × US$ 0,005 por GB = US$ 0,005

Os valores utilizados são referências ilustrativas
e não foram consultados em tempo real.

Os preços oficiais podem ser consultados em:

- https://aws.amazon.com/s3/pricing/
- https://aws.amazon.com/glue/pricing/
- https://aws.amazon.com/athena/pricing/

A estimativa não inclui possíveis custos adicionais
com requisições ao S3, transferência de dados,
armazenamento de logs e execuções repetidas.

O formato Parquet contribui para reduzir o volume
de armazenamento e de dados consultados.

Como a infraestrutura não foi provisionada na AWS,
não foi possível medir o custo real, o tempo de
processamento ou o volume final armazenado.

15.1. Estimativa de custos para um cenário de grande volume de dados
Considerando um possível crescimento do e-commerce MercadoFacil, foi elaborada uma simulação de custos para um cenário em que cada conjunto de dados possui um volume de 1 TB, totalizando 4 TB de armazenamento.

Para os cálculos, foi adotada a conversão de 1 TB equivalente a 1.000 GB e a tarifa ilustrativa de US$ 0,023 por GB armazenado mensalmente no Amazon S3.
Conjunto de dados	Volume	Custo mensal no S3
Eventos	1 TB	US$ 23,00
Produtos	1 TB	US$ 23,00
Avaliações	1 TB	US$ 23,00
Features	1 TB	US$ 23,00
Total	4 TB	US$ 92,00

O custo mensal estimado seria de US$ 92,00, considerando somente o armazenamento dos conjuntos de dados originais. Esse valor não inclui cópias adicionais nas camadas Silver e Gold, requisições, transferência de dados ou outros serviços da AWS.
Custos de processamento com AWS Glue
Para o processamento dos dados, foi considerado um cenário hipotético utilizando 10 workers do tipo G.1X, equivalentes a 10 DPUs, durante duas horas de execução, com uma tarifa ilustrativa de US$ 0,44 por DPU/hora.

O cálculo estimado é:
- Custo por execução: 10 DPUs × 2 horas × US$ 0,44 = US$ 8,80.
- Frequência de processamento: uma execução diária.
- Custo mensal: 30 execuções × US$ 8,80 = US$ 264,00.
Somando os custos estimados de armazenamento no S3 e processamento no Glue, seria obtido um custo mensal parcial de US$ 356,00.

Esse dimensionamento é apenas uma hipótese e não foi validado por testes na AWS. Além disso, seria necessário ajustar o timeout atual de 30 minutos do Glue para permitir uma execução de duas horas.
15.2. Comparação entre organizações físicas dos dados
A forma como os dados são armazenados influencia diretamente o desempenho das consultas e os custos de processamento. Para demonstrar essa diferença, foram considerados dois cenários: armazenamento em JSON sem particionamento e armazenamento em Parquet com particionamento.

O formato JSON possui uma estrutura textual, enquanto o Parquet utiliza armazenamento colunar, permitindo que ferramentas como o Amazon Athena realizem a leitura apenas das colunas necessárias. O particionamento também permite reduzir a quantidade de arquivos consultados quando são utilizados filtros adequados.

Considerando uma tarifa ilustrativa de US$ 5,00 por TB consultado no Athena, foi elaborada a seguinte comparação:
Característica	JSON sem partição	Parquet particionado
Armazenamento	Textual	Colunar
Volume hipotético consultado	1 TB	100 GB
Custo por consulta	US$ 5,00	US$ 0,50
Custo de 30 consultas	US$ 150,00	US$ 15,00

Custo estimado de 30 consultas
JSON sem partição
US$ 150,00


Parquet particionado
US$ 15,00




Economia hipotética90%

Redução estimada de custoUS$ 135,00



Nesse cenário, a utilização do Parquet particionado proporcionaria uma economia hipotética de 90% nos custos das consultas. Essa redução estaria relacionada à menor quantidade de dados lidos pelo Athena, devido ao armazenamento colunar, à compactação e ao particionamento.

Entretanto, essa economia depende da estrutura dos arquivos, dos filtros utilizados nas consultas e da distribuição dos dados entre as partições.
15.3. Estratégias para redução de custos
Com o crescimento do volume de dados, torna-se necessário adotar estratégias que permitam controlar os custos da infraestrutura sem comprometer a qualidade das análises.

Entre as possíveis estratégias, destacam-se:
- Retenção dos dados Raw por 30 dias: configurar políticas de ciclo de vida no Amazon S3 para excluir ou transferir dados antigos para classes de armazenamento mais econômicas, respeitando as necessidades de recuperação e auditoria.
- Compactação dos arquivos: utilizar formatos como Parquet com compressão, reduzindo o espaço de armazenamento e o volume de dados processados.
- Particionamento por data: organizar os eventos de acordo com suas datas, permitindo que as consultas acessem somente os períodos necessários.
- Redução de consultas desnecessárias: evitar consultas repetitivas, utilizar filtros e selecionar apenas as colunas relevantes, diminuindo o volume de dados lidos pelo Athena.
- Dimensionamento do Glue: ajustar a quantidade de workers e o tempo de processamento conforme a necessidade real do projeto.
- Utilização da camada Gold: aproveitar tabelas com informações previamente processadas e agregadas, evitando o processamento repetido dos dados originais.
Essas estratégias podem contribuir para uma arquitetura mais eficiente, escalável e economicamente sustentável.
15.4. Limitações da estimativa
Os valores apresentados nesta seção representam uma simulação de custos para um possível cenário de expansão do projeto. Os preços utilizados não foram verificados em tempo real e os volumes de armazenamento, processamento e consulta foram definidos como hipóteses para fins de análise.

Portanto, os números apresentados não correspondem a resultados medidos na AWS. A comparação prática de desempenho entre JSON sem particionamento e Parquet particionado permanece pendente, sendo necessária a realização de testes futuros para validar os tempos de execução, o volume efetivamente consultado e os custos reais da infraestrutura.

## 16. Remoção da infraestrutura

Após a conclusão dos testes e a coleta das evidências,
a infraestrutura poderá ser removida utilizando:

```powershell
terraform destroy
```

A remoção do bucket depende da configuração do
provisionador de destruição no main.tf.

O parâmetro --force remove os objetos não versionados
antes da exclusão do bucket.

Essa operação deve ser realizada somente após
a confirmação de que os dados não são mais necessários.

## 17. Status da implementação

Foram elaborados o código ETL, as regras de validação
da camada Silver, o tratamento dos registros rejeitados,
as tabelas Gold e a configuração da infraestrutura
utilizando Terraform.

As seguintes atividades não foram efetivamente
executadas ou comprovadas na AWS:

- Provisionamento com terraform apply.
- Criação efetiva do bucket S3.
- Validação do bloqueio de acesso público.
- Validação das permissões da LabRole.
- Envio dos dados em escala para o S3.
- Processamento de cinco milhões de eventos.
- Execução do AWS Glue Job.
- Geração dos arquivos Parquet na AWS.
- Execução do Glue Crawler.
- Consultas no Amazon Athena.
- Medição do desempenho e dos custos reais.
- Remoção da infraestrutura com terraform destroy.

Os comandos apresentados neste documento constituem
um roteiro de reprodução da implementação planejada.

Não são apresentados resultados, custos reais ou
evidências de execução em nuvem que não tenham sido
efetivamente obtidos.