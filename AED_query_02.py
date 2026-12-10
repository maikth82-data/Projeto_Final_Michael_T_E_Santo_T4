from pathlib import Path
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

pasta = Path(__file__).parent

for arquivo in ["query_02.csv"]:
    if not (pasta / arquivo).exists():
        raise FileNotFoundError(f"Salve {arquivo} na pasta {pasta}")

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 20)
pd.set_option("display.float_format", "{:,.2f}".format)
sns.set_theme(style="whitegrid")

pasta_graficos = pasta / "graficos"
pasta_graficos.mkdir(exist_ok=True)

def mostrar_grafico(nome_arquivo):
    plt.tight_layout()
    plt.savefig(pasta_graficos / nome_arquivo, dpi=110)
    plt.show()
    plt.close()

# =====================================================================
# ETAPA 1: CARREGANDO BASE DE DADOS E REALIZANDO ETL 
# =====================================================================

# 1. Leitura do arquivo bruto da Query 2
df_q2 = pd.read_csv("query_02.csv")

# 2. Padronização dos nomes das colunas para snake_case minúsculo
df_q2.columns = [col.strip().lower() for col in df_q2.columns]

# 3. Limpeza de espaços em colunas de texto
for col in df_q2.select_dtypes(include="object").columns:
  df_q2[col] = df_q2[col].str.strip()

# 4. Conversão de tipos e tratamento de valor ausente em estado_provincia
for col in ["employee_id", "salario"]:
  df_q2[col] = pd.to_numeric(df_q2[col], errors="coerce")

df_q2["estado_provincia"] = df_q2["estado_provincia"].fillna("Não informado")

# 5. Validação básica e exportação da base tratada
assert df_q2["employee_id"].is_unique, "Há EMPLOYEE_ID duplicado na Query 2!"
assert df_q2.isna().sum().sum() == 0, "Existem valores nulos na Query 2!"

print("\n - Verificação de dados nulos e duplicados - \n")
print("Linhas duplicadas:", df_q2.duplicated().sum())
print("Total de nulos:", df_q2.isnull().sum())

# =====================================================================
# ETAPA 2 - ESTATISTICA DESCRITIVAS 
# =====================================================================

print("\n - ESTATISTICAS DESCRITIVAS - \n")

dist_regiao = df_q2.groupby("regiao", as_index=False)["salario"].agg(
    media="mean",
    mediana="median",
    desvio_padrao="std",
    minimo="min",
    maximo="max",
)

dist_regiao = dist_regiao.sort_values("media", ascending=False).round(2)

print("\n--- DISTRIBUIÇÃO SALARIAL POR REGIÃO ---\n")
print(dist_regiao.to_string(index=False))