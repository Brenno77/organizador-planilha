<<<<<<< HEAD
import pandas as pd
import unicodedata

def tirar_acentos(texto):
    texto =unicodedata.normalize("NFKD", str(texto))
    return "".join(c for c in texto if not unicodedata.combining(c))

def limpar_valor(valor):
    if pd.isna(valor):
        return None
    if isinstance(valor, (int, float)):
        return float(valor)
    texto = str(valor).replace("R$", "").replace(" ", "").strip()
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    return float(texto)


df = pd.read_excel("dados/vendas_baguncadas.xlsx")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y", errors="coerce").fillna(pd.to_datetime(df["data"], format="%Y-%m-%d", errors="coerce"))
df["data"] = df["data"].dt.date
df["categoria"] = df["categoria"].astype(str).str.strip().apply(tirar_acentos).str.title()
df["valor"] = df["valor"].apply(limpar_valor)
df["produto"] = df["produto"].astype(str).str.strip()
df = df.dropna(subset=["data", "categoria", "valor", "produto"])
df = df.drop_duplicates()
df = df.sort_values("data")

print(df.columns)
print(df.head())
print(df["categoria"].unique())
df.info()

df.to_excel("saida/vendas_limpa.xlsx", index=False)

resumo = df.groupby("categoria")["valor"].sum().round(2)
print(resumo)
print(f"total vendido R$ {df['valor'].sum():.2f}")
resumo.to_excel("saida/resumo_por_categoria.xlsx")
=======
import pandas as pd
import unicodedata

def tirar_acentos(texto):
    texto =unicodedata.normalize("NFKD", str(texto))
    return "".join(c for c in texto if not unicodedata.combining(c))

def limpar_valor(valor):
    if pd.isna(valor):
        return None
    if isinstance(valor, (int, float)):
        return float(valor)
    texto = str(valor).replace("R$", "").replace(" ", "").strip()
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    return float(texto)


df = pd.read_excel("dados/vendas_baguncadas.xlsx")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y", errors="coerce").fillna(pd.to_datetime(df["data"], format="%Y-%m-%d", errors="coerce"))
df["data"] = df["data"].dt.date
df["categoria"] = df["categoria"].astype(str).str.strip().apply(tirar_acentos).str.title()
df["valor"] = df["valor"].apply(limpar_valor)
df["produto"] = df["produto"].astype(str).str.strip()
df = df.dropna(subset=["data", "categoria", "valor", "produto"])
df = df.drop_duplicates()
df = df.sort_values("data")

print(df.columns)
print(df.head())
print(df["categoria"].unique())
df.info()

df.to_excel("saida/vendas_limpa.xlsx", index=False)
>>>>>>> 425a374e2827a47c52d875248af1fad050505471
