# Regras de validação da camada Silver

## 1. Objetivo

A camada Silver do projeto MercadoFacil tem como objetivo garantir a qualidade, a consistência e a padronização dos dados provenientes da camada Raw, permitindo que apenas registros válidos sejam utilizados na geração das tabelas de negócio da camada Gold.

## 2. Tipos dos dados

Os campos dos eventos são convertidos para os seguintes tipos utilizando PySpark:

| Campo | Tipo |
|---|---|
| event_id | StringType |
| user_id | LongType |
| product_id | LongType |
| event_type | StringType |
| price | DecimalType(18,2) |
| ts | LongType |

## 3. Regras de validação

| Regra | Descrição | Motivo da rejeição |
|---|---|---|
| Identificador nulo | Identificadores obrigatórios ausentes ou event_id vazio. | id_nulo |
| Tipo incompatível | Valor original não nulo cuja conversão para o tipo esperado resulta em nulo. | tipo_invalido |
| Evento duplicado | Mais de um registro válido com o mesmo event_id. | evento_duplicado |
| Evento fora do domínio | Tipo diferente de view, add_to_cart ou purchase, incluindo valores nulos. | event_type_invalido |
| Preço inválido | Preço nulo ou negativo. | preco_invalido |
| Timestamp inválido | Timestamp nulo, igual a zero ou negativo. | timestamp_invalido |

## 4. Tratamento de duplicatas

A identificação de duplicatas é realizada utilizando o campo event_id.

O ETL utiliza uma função de janela do PySpark, particionada pelo identificador do evento, com ordenação crescente pelo timestamp e pelos demais campos utilizados como critérios de desempate.

O primeiro registro válido de cada identificador é mantido na camada Silver. Os registros válidos excedentes são encaminhados para a quarentena com o motivo evento_duplicado.

## 5. Tratamento dos registros rejeitados

Os registros que não atendem às regras de validação são separados dos registros válidos e encaminhados para a quarentena.

O ETL preserva representações textuais dos campos anteriores à conversão explícita dos tipos e adiciona a coluna motivo_rejeicao.

Quando um registro apresenta mais de uma irregularidade, é registrado o primeiro motivo identificado conforme a ordem das validações implementadas.

## 6. Armazenamento em Parquet

Os registros válidos são armazenados no formato Parquet na camada Silver, enquanto os registros rejeitados são armazenados separadamente na quarentena.

O formato Parquet foi escolhido por oferecer armazenamento colunar, compressão de dados, preservação dos tipos e maior eficiência nas consultas analíticas.

Os caminhos previstos na AWS são:

- Silver: s3://NOME_DO_BUCKET/silver/events/
- Quarentena: s3://NOME_DO_BUCKET/quarentena/

A escrita utiliza o modo overwrite, permitindo substituir os resultados de uma execução anterior.

## 7. Integração com a camada Gold

Somente os registros válidos da camada Silver são utilizados para gerar as tabelas:

- receita_por_categoria
- eventos_por_tipo

Essa separação reduz o impacto de dados inválidos nos indicadores de negócio.