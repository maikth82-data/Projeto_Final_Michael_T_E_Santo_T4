
## PROJETO FINAL ANALISE EXPLORAÓRIA DE DADOS 

**Aluno:** Michael Thomazoni do Espirito Santo  **Turma:** Visalização de Dados e Bussiness Inteligence T4

## OBJETIVOS 

Neste projeto o obejtivo e organizar a e analisar dados e transformá-los em analises que gerem insgihts, para entender as seguintes situações:

1. Entender melhor a distribuição dos salários entre cargos e departamentos.
2. Mapear a distribuição geográfica dos funcionários e os padrões de remuneração por região, país e cidade.


## BASE DE DADOS 

|TABELA | O QUE GUARDA | FATO OU DIMENSÃO |
|---| ---|---|
|**HR.EMPLOYEES**| dados cadastrais, data de admissão, salário e chaves de relacionamento dos funcionários| FATO | 
|**HR.DEPARTMENTS**| identificação e nomes dos departamentos e suas localidades| DIMENSÃO |
| **HR.JOBS**| títulos dos cargos e faixas salariais mínima e máxima | DIMENSÃO |
|**HR.LOCATIONS**| endereços, cidades e estados/províncias das unidades| DIMENSÃO|
|**HR.COUNTRIES**| países vinculados às localidades|DIMENSÃO|
|**HR.REGIONS**| macro-regiões geográficas|DIMENSÃO|
|**HR.JOB_HISTORY**| Registros históricos de alterações de cargo e departamento ao longo do tempo|FATO|

## PROBLEMA A SER RESOLVIDO:

A equipe de análise foi chamada para estudar os dados de RH da empresa, com foco em funcionários, cargos, departamentos, 
salários e distribuição geográfica. O objetivo é entender melhor a distribuição dos salários, 
a relação entre cargos e departamentos e os padrões de remuneração por região.

## ETAPA 01 - CONSULTA  E EXTRAÇÃO DOS DADOS 

**Extraçao de dados do banco de dados FreeSql**

A equipe de RH precisa das seguintes informações:

## Query 1 — Salário por Departamento e Cargo: 
Objetivo: analisar a distribuição de salários por departamento e cargo. 
Relacionamento sugerido: EMPLOYEES com LEFT JOIN em DEPARTMENTS e JOBS.

## Query 2 — Funcionários por Região (com localização)
Objetivo: analisar salários e distribuição geográfica (Cidade, Estado ou País).
Relacionamento sugerido: EMPLOYEES com LEFT JOIN em DEPARTMENTS, LOCATIONS, COUNTRIES e REGIONS.

**Resultado:** As consultas foram extraidas em formato .CSV e salvas no repositório do Github como **query_01.csv** e **query_02.csv**.

## ETAPA 02 - LIMPEZA E VALIDAÇÃO DOS DADOS 

Nesta etapa, os arquivos brutos exportados (`query_01.csv` e `query_02.csv`) foram processados em Python (`pandas`) para padronização estrutural, limpeza de inconsistência para a Análise Exploratória de Dados (AED).

### 1. Diagnóstico Inicial das Bases Brutas

* **`query_01.csv` (106 registros × 10 colunas):** ausência de valores nulos e de duplicatas (`employee_id` único), com todos os salários dentro do intervalo previsto entre `salario_min_cargo` e `salario_max_cargo`. A coluna `data_admissao` chegou no formato ISO (`YYYY-MM-DD) como texto (object)`.
* **`query_02.csv` (106 registros × 8 colunas):** ausência de duplicatas, mesmo conjunto de `employee_id` da primeira consulta e **01 valor nulo** em `estado_provincia` referente ao funcionário `Susan Jacobs` (`employee_id` 203).

### 2. Transformações e Regras Aplicadas

* **Padronização de nomes de colunas:** conversão de todos os cabeçalhos para `snake_case` minúsculo (`employee_id`, `nome_funcionario`, `salario`, `estado_provincia`, etc.). Esta ação foi realizada em ambas as bases de dados.

* **Limpeza de strings:** remoção de espaços em branco nas bordas (`str.strip()`) em colunas textuais de ambas as bases de dados.

* **Conversão de tipos:** conversão de `data_admissao` para data (`YYYY-MM-DD`) e validação dos campos numéricos (`employee_id`, `department_id`, `salario`, `salario_min_cargo`, `salario_max_cargo`). Ação realizada na base de dados **`query_01.csv`**.

* **Tratamento de valores ausentes:** preenchimento do único valor nulo em `estado_provincia` com `"Não informado"`, preservando o registro na análise geográfica. Ação realizada na base de dados **`query_02.scv`**.

* **Validações pós-ETL:** `0` valores nulos residuais em ambas as bases, unicidade de `employee_id` confirmada e correspondência exata dos 106 funcionários entre os dois datasets.

* **Arquivos processados:**
  * `query_01.csv` (**106 linhas × 10 colunas**)
  * `query_02.csv`(**106 linhas × 8 colunas**)

## ETAPA 02 - ANALISE EXPLORATÓRIA DOS DADOS QUERY_01.CSV

## ESTATISTICAS DESCRITIVAS:

|MEDIDA|SALÁRIO| 
|---|---|
Média|6,456.65|
Mediana|6.150,00|
Mínimo|2,100.00|
Máximo|24,000.00|
Desvio padrão|3,927.80|

* **Média salarial:** o salário médio registrado é de 6,456.75, representando a média aritmética das remunerações dos 106 funcionários.

* **Mediana:** O valor de 6.150,00 indica que metade dos funcionários possui remuneração igual ou inferior a esse valor, enquanto a outra metade possui remuneração igual ou superior.

* **Desvio padrão:** O resultado de 3,927.80 demonstra que existe uma dispersão considerável dos salários em relação à média.

* **Amplitude:** A diferença entre o maior e o menor salário é de 21,900.00, evidenciando uma distância significativa entre os extremos da distribuição.

* **Funcionários por departamento:** Observa-se que Shipping possui a maior quantidade de funcionários 45 colaboradores, seguido por Sales 34 colaboradores. Os dois departamentos representam aproximadamente 74% da quantidade total de registros da empresa.

* **Funcionários por cargo:** Sales Representative é o cargo com maior vinculo de funcionários com 29 colaboradores, representando aproximadamente 27% dos funcionários. Shipping Clerk e Stock Clerk aparecem na sequência, ambos com 20 funcionários.

* **Folha salarial:** A folha salarial tem um total de R$ 684,416.00.

* **Salário máximo:** O maior salário pago pela empresa é de 24,000.00

* **Salário mínimo:** O menor salário pago pela empresa é de 2,100.00

## ANALISE EXPLORATÓRIA DOS DADOS

### Identificação de outleirs

Em relação aos outliers, foi identificado  **01 salário** acima do limite superior. O registro é do departamento Executive, cargo President, com salário de 24,000.00.
Este outlier não pode ser considerado um erro, a remuneração está dentro da faixa salarial para o cargo devia a posição hierarquica do cargo na empresa.
Na repesentação gráfica é possível observar o outlier em relação aos demais salários:

![alt text](<graficos/query_01_BloxSpot Outlier.png>)