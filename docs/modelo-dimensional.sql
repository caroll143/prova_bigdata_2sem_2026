CREATE TABLE dim_produto (
    product_id BIGINT PRIMARY KEY,
    title VARCHAR(255),
    category VARCHAR(100),
    brand VARCHAR(100),
    price DECIMAL(18, 2)
);

CREATE TABLE dim_usuario (
    user_id BIGINT PRIMARY KEY
);

CREATE TABLE dim_tempo (
    data_id INTEGER PRIMARY KEY,
    data DATE NOT NULL,
    dia INTEGER NOT NULL,
    mes INTEGER NOT NULL,
    ano INTEGER NOT NULL
);

CREATE TABLE fato_compras (
    event_id VARCHAR(100) PRIMARY KEY,
    product_id BIGINT NOT NULL,
    user_id BIGINT NOT NULL,
    data_id INTEGER NOT NULL,
    receita DECIMAL(18, 2) NOT NULL,
    quantidade INTEGER NOT NULL DEFAULT 1,

    FOREIGN KEY (product_id)
        REFERENCES dim_produto(product_id),

    FOREIGN KEY (user_id)
        REFERENCES dim_usuario(user_id),

    FOREIGN KEY (data_id)
        REFERENCES dim_tempo(data_id)
);

-- Pergunta de negocio:
-- Quais categorias apresentam a maior receita?

SELECT
    p.category,
    SUM(f.receita) AS revenue
FROM fato_compras f
INNER JOIN dim_produto p
    ON f.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC, p.category ASC
LIMIT 5;