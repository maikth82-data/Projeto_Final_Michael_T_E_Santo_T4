from pathlib import Path
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

pasta = Path(__file__).parent

for arquivo in ["query_01.csv"]:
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

# 01 - Carregando o Dataset  
df_q1 = pd.read_csv(pasta / "query_01.csv")

# 02 verificando o formato dos dados 
print("\n - Verificando o formato dos dados - \n")
print(df_q1.head())
print(df_q1.shape)
df_q1.info()

# 03 - Padronizando cabeçalhos do dataset 
print("\n - Padronizando os titulos das colunas - \n")
df_q1.columns = df_q1.columns.str.lower()
print(df_q1.columns.tolist())

# 04 Limpeza de espaços em colunas de texto
for col in df_q1.select_dtypes(include="object").columns:
  df_q1[col] = df_q1[col].str.strip()

# 05. Conversão de tipos (data sem hora e campos numéricos)
print("\n - Covertendo coluna data para datetime e colunas para dados númericos - \n")
df_q1["data_admissao"] = pd.to_datetime(
    df_q1["data_admissao"], utc=True, errors="coerce"
)


# 06 Conversão das colunas texto para dados numéricos 
for col in [
    "employee_id",
    "department_id",
    "salario",
    "salario_min_cargo",
    "salario_max_cargo",
]:
  df_q1[col] = pd.to_numeric(df_q1[col], errors="coerce")
df_q1.info()

# 07 Verificando se há dados nulos e duplicados
print("\n - Verificação de dados nulos e duplicados - \n")
print("Linhas duplicadas:", df_q1.duplicated().sum())
print("Total de nulos:", df_q1.isnull().sum())

# =====================================================================
# ETAPA 2 - ESTATISTICA DESCRITIVAS 
# =====================================================================

print("\n - ESTATISTICAS DESCRITIVAS - \n")

# 01 Estatisticas básicas salários 
print("\n - Resmo estatistico salarios - \n")
cols_numericas = ["salario"]

for col in cols_numericas:
  serie = df_q1[col]
  print(f"=== {col} ===")
  print(f"Média:          {serie.mean():,.2f}")
  print(f"Mediana:        {serie.median():,.2f}")
  print(f"Mínimo:         {serie.min():,.2f}")
  print(f"Máximo:         {serie.max():,.2f}")
  print(f"Desvio padrão:  {serie.std():,.2f}\n")

# 02 Departamento x salários 
print("\n--- Departamento X Salário ---")

estatisticas_departamento = df_q1.groupby("departamento").agg(
    media=("salario", "mean"),
    mediana=("salario", "median"),
    minimo=("salario", "min"),
    maximo=("salario", "max"),
    desvio_padrao=("salario", "std")
)
estatisticas_departamento = estatisticas_departamento.sort_values(
    by="media",
    ascending=False
)
print(estatisticas_departamento.round(2).to_string())

# 03  Cargo x salários 
print("\n--- Cargo X Salário ---")

estatisticas_cargo = df_q1.groupby("cargo").agg(
    media=("salario", "mean"),
    mediana=("salario", "median"),
    minimo=("salario", "min"),
    maximo=("salario", "max"),
    desvio_padrao=("salario", "std")
)
estatisticas_cargo = estatisticas_cargo.sort_values(
    by="media",
    ascending=False
)
print(estatisticas_cargo.round(2).to_string())

# 02 Amplitude salarial 
print("\n - Amplitude salarial - \n")
amplitude = df_q1["salario"].max() - df_q1["salario"].min()
print(f"A amplitude salarial é de: R$ {amplitude:,.2f}")

# 04 Contagem funcionários por departamento 
print("\n - Contagem funcionários departamentos (valida função WHERE) - \n")
print(df_q1['departamento'].value_counts())

# 05 Distribuição colaboradores por cargo
print("\n - Distribuição colaboradores por cargo - \n")
print(df_q1["cargo"].value_counts())



# =====================================================================
# ETAPA 3 - ANALISE EXPLORATÓRIA DOS DADOS 
# =====================================================================
print("\n--- INICIO ANALISE EXPLORATÓRIA DOS DADOS---")
# 01 Investigação de outliers

q1 = df_q1["salario"].quantile(0.25)
q3 = df_q1["salario"].quantile(0.75)
iqr = q3 - q1
limite_inferior = q1 - 1.5 * iqr
limite_superior = q3 + 1.5 * iqr
outliers = df_q1[
    (df_q1["salario"] < limite_inferior) |
    (df_q1["salario"] > limite_superior)
]
print("\n--- POSSÍVEIS OUTLIERS ---")
print(outliers[[
    "departamento",
    "cargo",
    "salario"
]])

# Grafíco identificação de outlier 
plt.figure(figsize=(10, 4))
plt.boxplot(df_q1["salario"],vert=False, patch_artist=True)

plt.title("Distribuição Salarial: Outlier")
plt.xlabel("Salário")

plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
mostrar_grafico("query_01_BloxSpot Outlier")



# 02  Grafico distribuição salários X Qauntidade funcionários

plt.figure(figsize=(10, 6))

plt.hist(df_q1["salario"],bins=20,edgecolor="black")

# Média e mediana
media = df_q1["salario"].mean()
mediana = df_q1["salario"].median()

plt.axvline(media, linestyle="--",label=f"Média: {media:.2f}")

plt.axvline(mediana, linestyle=":",label=f"Mediana: {mediana:.2f}")

plt.title("Distribuição dos Salários dos Funcionários")
plt.xlabel("Salário")
plt.ylabel("Quantidade de Funcionários")
plt.legend()
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()
mostrar_grafico("query_01_histogrma_salario_funcionários")


# 03 Distribuição salarial por departamento
print("\n--- SALÁRIOS POR DEPARTAMENTO ---")

departamento = df_q1.groupby("departamento").agg(
    funcionarios=("employee_id", "count"),
    folha_total=("salario", "sum"),
    media=("salario", "mean"),
    mediana=("salario", "median"),
    menor_salario=("salario", "min"),
    maior_salario=("salario", "max")
)

departamento["participacao_funcionarios"] = (
    departamento["funcionarios"] / len(df_q1) * 100
)

departamento["participacao_folha"] = (
    departamento["folha_total"] / df_q1["salario"].sum() * 100
)
print(departamento.round(2))

#  Gráfico Participação salarial por departamento

grafico_depto = departamento.sort_values(
    by="participacao_funcionarios",
    ascending=True
)
y = np.arange(len(grafico_depto))
altura = 0.38
plt.figure(figsize=(11, 7))
barras_func = plt.barh(
    y - altura / 2,
    grafico_depto["participacao_funcionarios"],
    height=altura,
    label="Participação dos funcionários"
)
barras_folha = plt.barh(
    y + altura / 2,
    grafico_depto["participacao_folha"],
    height=altura,
    label="Participação na soma dos salários"
)
plt.bar_label(barras_func, fmt="%.2f%%", padding=4)
plt.bar_label(barras_folha, fmt="%.2f%%", padding=4)
plt.yticks(y, grafico_depto.index)
plt.title("Participação de Funcionários x Soma dos Salários")
plt.xlabel("Participação (%)")
plt.ylabel("Departamento")
plt.legend()
plt.grid(axis="x", alpha=0.3)
plt.xlim(
    0,
    max(
        grafico_depto["participacao_funcionarios"].max(),
        grafico_depto["participacao_folha"].max()
    ) * 1.20
)
plt.tight_layout()
mostrar_grafico("query_01_participacao_salarios_departamento")



#  04 Distribuição salarial por cargo

print("\n---SALARIOS POR CARGO ---")

cargo = df_q1.groupby("cargo").agg(
    funcionarios=("employee_id", "count"),
    folha_total=("salario", "sum"),
    media=("salario", "mean"),
    mediana=("salario", "median"),
    menor_salario=("salario", "min"),
    maior_salario=("salario", "max")
)
cargo["participacao_funcionarios"] = (
    cargo["funcionarios"] / len(df_q1) * 100
)
cargo["participacao_folha"] = (
    cargo["folha_total"] / df_q1["salario"].sum() * 100
)
cargo = cargo.sort_values(
    by="media",
    ascending=False
)
print(cargo.round(2))

df_q1["data_admissao"] = pd.to_datetime(
    df_q1["data_admissao"],
    errors="coerce"
)

#  05 Anlise Cargos X Departamentos  

print("\n--- ANÁLISE DE CARGOS POR DEPARTAMENTO ---")

depto_cargo = df_q1.groupby(
    ["departamento", "cargo"]
).agg(
    funcionarios=("employee_id", "count"),
    folha_total=("salario", "sum"),
    media_salarial=("salario", "mean"),
    mediana=("salario", "median"),
    menor_salario=("salario", "min"),
    maior_salario=("salario", "max")
)

print(depto_cargo.round(2))

# 06 Quantidade de contratações por ano

admissoes_ano = (
    df_q1.dropna(subset=["data_admissao"])
    .groupby(df_q1["data_admissao"].dt.year)
    .size()
    .sort_index()
)
print("\n--- CONTRATAÇÕES POR ANO ---")
print(admissoes_ano)


