# Modelo dimensional — MercadoFacil

## Objetivo

Organizar os dados de compras em uma estrutura dimensional que facilite consultas analíticas sobre receita, produtos, consumidores e períodos.

## Modelo estrela

O modelo proposto possui uma tabela fato central e três tabelas dimensão.

### fato_compras

- Granularidade: uma linha por evento de compra.
- Chave primária: event_id.
- Chaves estrangeiras: product_id, user_id e data_id.
- Medidas: receita e quantidade de compras.

### dim_produto

- Chave primária: product_id.
- Atributos: title, category, brand e price.
- Finalidade: permitir análises por produto, categoria e marca.

### dim_usuario

- Chave primária: user_id.
- Finalidade: identificar consumidores e permitir agregações de receita por usuário.

### dim_tempo

- Chave primária: data_id.
- Atributos: data, dia, mês e ano.
- Finalidade: permitir análises temporais das compras.

## Relacionamentos

Cada registro da tabela fato está associado a um produto, um usuário e uma data.

As dimensões possuem relacionamento de um para muitos com a tabela fato.

## Justificativa

O modelo estrela separa as medidas quantitativas dos atributos descritivos, facilitando consultas de agregação e reduzindo a complexidade das análises.

A receita utiliza o preço registrado no evento de compra, preservando o valor da transação em vez de utilizar o preço atual do catálogo.

## Pergunta de negócio

Quais categorias de produtos apresentam a maior receita de vendas?

A consulta analítica realiza a junção entre fato_compras e dim_produto, agrupa os registros por categoria e ordena a receita de forma decrescente.

O modelo dimensional é uma proposta de organização analítica. Sua definição SQL está disponível no arquivo modelo-dimensional.sql.