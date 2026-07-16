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



BASE_DIR = Path(__file__).resolve().parent.parent
ARQUIVO = BASE_DIR / "estoque_tratado.csv"


df = pd.read_csv(
    ARQUIVO,
    sep=";",
    encoding="utf-8-sig"
)

print("Base carregada com sucesso!")
print(df.head())


df["data_entrada"] = pd.to_datetime(df["data_entrada"])
df["ultima_venda"] = pd.to_datetime(df["ultima_venda"])


df.to_sql(
    "estoque",
    engine,
    if_exists="append",
    index=False
)

print("\nDados importados com sucesso!")