# Fundamentos de Big Data — MercadoFacil

## 1. Características de Big Data

O projeto MercadoFacil utiliza conceitos de Big Data para armazenar, processar e analisar informações relacionadas ao comportamento dos consumidores em um ambiente de comércio eletrônico. Essas características podem ser representadas pelos cinco Vs de Big Data.

### Volume

O volume está relacionado à quantidade de dados que precisam ser armazenados e processados. No projeto, foram realizados testes com uma amostra de 60 eventos e uma escala reduzida de 1.000 eventos, enquanto o cenário de maior escala prevê o processamento de cinco milhões de eventos.

Os tamanhos dos arquivos obtidos nos testes locais foram:

| Indicador | Amostra | Escala reduzida |
|---|---:|---:|
| Quantidade de eventos | 60 | 1.000 |
| Eventos JSONL | 7.790 bytes | 129.335 bytes |
| Eventos Parquet | 5.798 bytes | 24.494 bytes |
| Features Parquet | 6.009 bytes | 24.295 bytes |
| Avaliações JSONL | 1.787 bytes | 29.666 bytes |

Na escala reduzida, o arquivo de eventos em JSONL apresentou um tamanho de aproximadamente 129,34 KB, enquanto o arquivo Parquet apresentou 24,49 KB.

Essa diferença representa uma redução de aproximadamente 81,06% no espaço de armazenamento dos eventos. O resultado demonstra a vantagem do formato Parquet nas condições testadas, principalmente quando existe a necessidade de armazenar grandes quantidades de informações.

### Variedade

A variedade está relacionada aos diferentes tipos e formatos de dados utilizados no projeto. O MercadoFacil trabalha com eventos de navegação, informações de produtos, avaliações de consumidores e características utilizadas no treinamento de modelos de Machine Learning.

Essas informações são representadas em formatos como JSON, JSONL, Parquet e TXT. Cada formato possui características específicas e atende a diferentes necessidades de armazenamento e processamento.

### Velocidade

A velocidade representa a rapidez com que os dados são gerados, recebidos e processados.

Em um ambiente de comércio eletrônico, eventos de visualização, adição ao carrinho e compra podem ser gerados continuamente pelos usuários. Por esse motivo, o projeto utiliza técnicas de processamento incremental e ferramentas de processamento distribuído.

Os testes locais permitiram verificar o funcionamento dessas técnicas, porém não foi realizada uma medição específica da taxa de ingestão de eventos por segundo. Portanto, não é possível afirmar qual seria a capacidade máxima de recebimento de dados da solução.

### Veracidade

A veracidade está relacionada à qualidade e à confiabilidade das informações.

Para garantir a qualidade dos dados, foram implementadas regras de validação capazes de identificar eventos duplicados, preços inválidos, identificadores nulos, tipos de eventos incorretos e timestamps inválidos.

No teste local realizado em 08/12/2026, foram processados 