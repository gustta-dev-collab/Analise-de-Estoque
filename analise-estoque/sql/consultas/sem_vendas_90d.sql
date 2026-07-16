SELECT
produto,
dias_sem_venda
FROM estoque
WHERE dias_sem_venda > 90
ORDER BY dias_sem_venda DESC;