SELECT
produto,
MAX(preco_unitario)
FROM estoque
GROUP BY produto
ORDER BY MAX(preco_unitario) DESC
LIMIT 1;