import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
ARQUIVO = BASE_DIR / "dados" / "estoque.csv"

print(f"Arquivo encontrado em: {ARQUIVO}")


df = pd.read_csv(
    ARQUIVO,
    sep=";",
    encoding="utf-8-sig"
)

print("=" * 60)
print("BASE ORIGINAL")
print("=" * 60)
print(df.head())


df.columns = (
    df.columns
      .str.strip()
      .str.lower()
      .str.replace(" ", "_")
      .str.replace("á", "a")
      .str.replace("ã", "a")
      .str.replace("â", "a")
      .str.replace("é", "e")
      .str.replace("ê", "e")
      .str.replace("í", "i")
      .str.replace("ó", "o")
      .str.replace("ô", "o")
      .str.replace("ú", "u")
      .str.replace("ç", "c")
)


df.drop_duplicates(inplace=True)


df.dropna(inplace=True)


df["data_entrada"] = pd.to_datetime(
    df["data_entrada"],
    format="%d/%m/%Y"
)

df["ultima_venda"] = pd.to_datetime(
    df["ultima_venda"],
    format="%d/%m/%Y"
)


df["valor_estoque"] = (
    df["quantidade"] *
    df["preco_unitario"]
)


hoje = pd.Timestamp.today()

df["dias_sem_venda"] = (
    hoje - df["ultima_venda"]
).dt.days


def classificar(qtd):

    if qtd < 20:
        return "Crítico"

    elif qtd <= 100:
        return "Normal"

    else:
        return "Excesso"


df["status"] = df["quantidade"].apply(classificar)


print("\n")
print("=" * 60)
print("RELATÓRIO DO ESTOQUE")
print("=" * 60)

print(f"Total de produtos: {len(df)}")
print(f"Valor total em estoque: R$ {df['valor_estoque'].sum():,.2f}")
print(f"Produtos críticos: {(df['status'] == 'Crítico').sum()}")
print(f"Produtos normais: {(df['status'] == 'Normal').sum()}")
print(f"Produtos em excesso: {(df['status'] == 'Excesso').sum()}")

print("\nCinco primeiros registros:")
print(df.head())


ARQUIVO_SAIDA = BASE_DIR / "estoque_tratado.csv"

df.to_csv(
    ARQUIVO_SAIDA,
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

print("\nBase tratada salva com sucesso!")
print(f"Arquivo salvo em: {ARQUIVO_SAIDA}")
