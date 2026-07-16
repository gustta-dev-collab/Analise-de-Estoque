SELECT
fornecedor,
COUNT(*) AS total
FROM estoque
GROUP BY fornecedor
ORDER BY total DESC;