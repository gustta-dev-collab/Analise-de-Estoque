CREATE TABLE estoque (

    id_produto SERIAL PRIMARY KEY,

    produto VARCHAR(100) NOT NULL,

    categoria VARCHAR(50),

    fornecedor VARCHAR(100),

    quantidade INT,

    preco_unitario NUMERIC(10,2),

    valor_estoque NUMERIC(12,2),

    data_entrada DATE,

    ultima_venda DATE,

    dias_sem_venda INT,

    status VARCHAR(20),

    cidade VARCHAR(60),

    estado CHAR(2)

);