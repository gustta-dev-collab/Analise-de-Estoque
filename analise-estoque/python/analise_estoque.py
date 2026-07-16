import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus
from pathlib import Path


USUARIO = "postgres"
SENHA = quote_plus("Gustavo@12")
HOST = "localhost"
PORTA = "5432"
BANCO = "projeto_estoque"

engine = create_engine(
    f"postgresql+psycopg2://{USUARIO}:{SENHA}@{HOST}:{PORTA}/{BANCO}"
)


df = pd.read_sql("SELECT * FROM estoque", engine)

print("\nBase carregada com sucesso!")
print(df.head())


valor_total = df["valor_estoque"].sum()

quantidade_total = df["quantidade"].sum()

produtos_criticos = (df["status"] == "Crítico").sum()

dias_medios = round(df["dias_sem_venda"].mean(), 1)

print("\n========== KPIs ==========")

print(f"Valor total em estoque : R$ {valor_total:,.2f}")

print(f"Quantidade total       : {quantidade_total}")

print(f"Produtos críticos      : {produtos_criticos}")

print(f"Dias médios sem venda  : {dias_medios}")


print("\nTOP 10 PRODUTOS MAIS CAROS")

top = df.sort_values(
    by="valor_estoque",
    ascending=False
).head(10)

print(top[["produto", "categoria", "valor_estoque"]])


categoria = (
    df.groupby("categoria")["valor_estoque"]
      .sum()
      .sort_values(ascending=False)
)

print("\nValor por categoria")

print(categoria)


estado = (
    df.groupby("estado")["valor_estoque"]
      .sum()
      .sort_values(ascending=False)
)

print("\nValor por estado")

print(estado)


criticos = df[df["status"] == "Crítico"]

print("\nProdutos críticos")

print(
    criticos[
        [
            "produto",
            "quantidade",
            "valor_estoque"
        ]
    ]
)


BASE = Path(__file__).resolve().parent.parent

PASTA = BASE / "relatorios"

PASTA.mkdir(exist_ok=True)

ARQUIVO = PASTA / "relatorio_final.csv"

df.sort_values(
    by="valor_estoque",
    ascending=False
).to_csv(
    ARQUIVO,
    index=False,
    encoding="utf-8-sig"
)

print("\nRelatório exportado com sucesso!")

print(ARQUIVO)
