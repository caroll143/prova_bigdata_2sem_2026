# Análise dos resultados — MercadoFacil

## Resultados obtidos na amostra

O processamento local analisou 60 eventos, 10 produtos e 15 avaliações de consumidores.

### Eventos

| Tipo de evento | Quantidade |
|---|---:|
| Visualização | 40 |
| Adição ao carrinho | 14 |
| Compra | 6 |
| Total | 60 |

As compras representam 10% do total de eventos. A razão entre compras e visualizações é de 15%, enquanto a razão entre compras e adições ao carrinho é de aproximadamente 42,86%.

Essas proporções são indicadores agregados e não representam necessariamente a conversão individual dos usuários, pois não foi reconstruída a jornada de cada consumidor.

### Receita por categoria

| Categoria | Receita | Participação |
|---|---:|---:|
| Livros | R$ 885,52 | 48,76% |
| Eletrônicos | R$ 679,58 | 37,42% |
| Moda | R$ 251,16 | 13,83% |
| Total | R$ 1.816,26 | Aproximadamente 100% |

A categoria de livros apresentou a maior receita, apesar de possuir três produtos no catálogo, enquanto eletrônicos possui quatro produtos.

Foram identificados seis usuários com receita.

### Machine Learning

O modelo DecisionTreeClassifier apresentou acurácia de 0,9444, equivalente a 94,44%.

Foram utilizadas as características price, price_ratio e user_bucket. A variável event_type_idx foi excluída para evitar vazamento de informação, pois pode fornecer informações diretamente relacionadas à conversão que se deseja prever.

A linha de base escolhida é um classificador que sempre prevê a classe majoritária do conjunto de treinamento. Essa comparação permite verificar se o modelo aprende padrões além da distribuição das classes.

O resultado da linha de base será registrado após sua execução.

A acurácia elevada não garante capacidade de generalização, especialmente devido ao tamanho reduzido da amostra. Recomenda-se avaliar também precisão, recall, F1-score e matriz de confusão.

### Análise de sentimentos

| Sentimento | Quantidade | Percentual |
|---|---:|---:|
| Negativo | 10 | 66,67% |
| Neutro | 3 | 20,00% |
| Positivo | 2 | 13,33% |

Na amostra, todas as avaliações com notas 1 e 2 foram classificadas como negativas. As avaliações com nota 3 foram classificadas como neutras, e as avaliações com nota 4 foram classificadas como positivas.

Considerando essa correspondência entre notas e sentimentos, houve concordância nas 15 avaliações analisadas.

Entretanto, os textos são sintéticos e repetitivos, o que facilita a classificação por palavras-chave.

### Limitações e melhorias

A abordagem baseada em léxico apresenta dificuldades para interpretar sarcasmo, ironia, negações, ambiguidades e palavras não presentes no vocabulário.

Como melhorias, recomenda-se ampliar o vocabulário, utilizar técnicas de processamento de linguagem natural mais avançadas e avaliar o modelo com textos reais e diversificados.

## Resultados em escala

Os resultados do processamento em escala serão registrados após a execução do ambiente AWS, incluindo volume processado, tempo de execução, registros rejeitados e indicadores das tabelas Gold.

## Conclusão

O processamento local permitiu integrar diferentes técnicas de Big Data e produzir indicadores relacionados ao comportamento dos consumidores, receita, catálogo de produtos e satisfação dos clientes da MercadoFacil.

Análise dos resultados de Machine Learning
O modelo Decision Tree apresentou uma acurácia de 94,44%, enquanto o modelo de referência (baseline) obteve 88,89%. Dessa forma, foi observada uma melhoria de aproximadamente 5,56 pontos percentuais, indicando um desempenho superior da árvore de decisão no conjunto de teste.

Entretanto, a base de dados apresenta um desequilíbrio entre as classes, contendo 54 registros sem conversão (90%) e apenas 6 registros com conversão (10%). Essa diferença influencia diretamente a avaliação do modelo, pois é possível obter uma acurácia elevada simplesmente classificando a maioria dos registros como não convertidos.

Além disso, considerando que o conjunto de teste possui apenas 18 registros, a melhoria obtida pelo Decision Tree corresponde a uma única previsão correta adicional, passando de 16 para 17 acertos.

Portanto, apesar de o modelo apresentar um resultado superior ao baseline, a acurácia isolada não garante que ele seja capaz de identificar corretamente as conversões. Para uma avaliação mais completa, seria interessante utilizar métricas complementares, como precisão, recall, F1-score e matriz de confusão, além de realizar testes com uma quantidade maior de dados.

Os resultados são promissores, porém devem ser interpretados considerando as limitações da amostra e o desequilíbrio entre as classes.