SELECT
produto,
quantidade,
status
FROM estoque
WHERE status = 'Crítico'
ORDER BY quantidade;