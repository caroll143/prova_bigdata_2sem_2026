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