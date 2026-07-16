SELECT
categoria,
ROUND(AVG(preco_unitario),2) AS preco_medio
FROM estoque
GROUP BY categoria
ORDER BY preco_medio DESC;