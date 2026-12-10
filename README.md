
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


### Departamento x Salário

| Departamento | Média salarial | Mediana | Mínimo | Máximo | Desvio padrão |
|---|---:|---:|---:|---:|---:|
| Executive | 19.333,33 | 17.000,00 | 17.000 | 24.000 | 4.041,45 |
| Accounting | 10.154,00 | 10.154,00 | 8.300 | 12.008 | 2.621,95 |
| Public Relations | 10.000,00 | 10.000,00 | 10.000 | 10.000 | — |
| Marketing | 9.500,00 | 9.500,00 | 6.000 | 13.000 | 4.949,75 |
| Sales | 8.955,88 | 8.900,00 | 6.100 | 14.000 | 2.033,68 |
| Finance | 8.601,33 | 8.000,00 | 6.900 | 12.008 | 1.804,13 |
| Human Resources | 6.500,00 | 6.500,00 | 6.500 | 6.500 | — |
| IT | 5.760,00 | 4.800,00 | 4.200 | 9.000 | 1.925,62 |
| Administration | 4.400,00 | 4.400,00 | 4.400 | 4.400 | — |
| Purchasing | 4.150,00 | 2.850,00 | 2.500 | 11.000 | 3.362,59 |
| Shipping | 3.475,56 | 3.100,00 | 2.100 | 8.200 | 1.488,01 |

**Observação:** o desvio padrão aparece como — nos departamentos com apenas um funcionário, pois não existem observações suficientes para calcular o desvio padrão.


### Análise Estatística — Cargo x Salário


| Cargo | Média salarial | Mediana | Mínimo | Máximo | Desvio padrão |
|---|---:|---:|---:|---:|---:|---:|
| President | 24.000,00 | 24.000,00 | 24.000 | 24.000 | — |
| Administration Vice President | 17.000,00 | 17.000,00 | 17.000 | 17.000 | 0,00 |
| Marketing Manager | 13.000,00 | 13.000,00 | 13.000 | 13.000 | — |
| Sales Manager | 12.200,00 | 12.000,00 | 10.500 | 14.000 | 1.524,80 |
| Finance Manager | 12.008,00 | 12.008,00 | 12.008 | 12.008 | — |
| Accounting Manager | 12.008,00 | 12.008,00 | 12.008 | 12.008 | — |
| Purchasing Manager | 11.000,00 | 11.000,00 | 11.000 | 11.000 | — |
| Public Relations Representative | 10.000,00 | 10.000,00 | 10.000 | 10.000 | — |
| Sales Representative | 8.396,55 | 8.400,00 | 6.100 | 11.500 | 1.529,35 |
| Public Accountant | 8.300,00 | 8.300,00 | 8.300 | 8.300 | — |
| Accountant | 7.920,00 | 7.800,00 | 6.900 | 9.000 | 766,16 |
| Stock Manager | 7.280,00 | 7.900,00 | 5.800 | 8.200 | 1.066,30 |
| Human Resources Representative | 6.500,00 | 6.500,00 | 6.500 | 6.500 | — |
| Marketing Representative | 6.000,00 | 6.000,00 | 6.000 | 6.000 | — |
| Programmer | 5.760,00 | 4.800,00 | 4.200 | 9.000 | 1.925,62 |
| Administration Assistant | 4.400,00 | 4.400,00 | 4.400 | 4.400 | — |
| Shipping Clerk | 3.215,00 | 3.100,00 | 2.500 | 4.200 | 547,99 |
| Stock Clerk | 2.785,00 | 2.700,00 | 2.100 | 3.600 | 453,38 |
| Purchasing Clerk | 2.780,00 | 2.800,00 | 2.500 | 3.100 | 238,75 |

**Observação:** o desvio padrão aparece como — quando existe apenas um funcionário no cargo, pois não há observações suficientes para calcular o desvio padrão.


### Analise estatística geral Salário


|MEDIDA|SALÁRIO| 
|---|---|
Média|6,456.65|
Mediana|6.150,00|
Mínimo|2,100.00|
Máximo|24,000.00|
Desvio padrão|3,927.80|

* **Amplitude:** A diferença entre o maior e o menor salário é de 21,900.00, evidenciando uma distância significativa entre os extremos da distribuição.

* **Funcionários por departamento:** Observa-se que Shipping possui a maior quantidade de funcionários 45 colaboradores, seguido por Sales 34 colaboradores. Os dois departamentos representam aproximadamente 74% da quantidade total de registros da empresa.

* **Funcionários por cargo:** Sales Representative é o cargo com maior vinculo de funcionários com 29 colaboradores, representando aproximadamente 27% dos funcionários. Shipping Clerk e Stock Clerk aparecem na sequência, ambos com 20 funcionários.

* **Folha salarial:** A folha salarial tem um total de R$ 684,416.00.


## ANALISE EXPLORATÓRIA DOS DADOS 

### Identificação de outleirs:

Em relação aos outliers, foi identificado  **01 salário** acima do limite superior. O registro é do departamento Executive, cargo President, com salário de 24,000.00.
Este outlier não pode ser considerado um erro, a remuneração está dentro da faixa salarial para o cargo devia a posição hierarquica do cargo na empresa.
Na repesentação gráfica é possível observar o outlier em relação aos demais salários:

![Identificação outlier](graficos/query_01_BloxSpot Outlier.png)

### Analise gráfica Distribuição salario X Quantidade funcionários:

A análise do histograma demonstra que existe uma concentração de funcionários nas faixas salariais inferiores, especialmente no intervalo entre 2.100 menor salário a perto dos 5.000, que reúne aproximadamente 28,3% dos registros.
Observa-se também uma distribuição assimétrica positiva, evidenciada pela média salarial de 6.456,75, superior à mediana de 6.150,00. Isso indica que remunerações mais elevadas influenciam o valor médio da organização.
Outro aspecto relevante é a presença de poucos salários em patamares elevados, com destaque para o valor de 24.000, identificado como possível outlier anteriormente.
Os resultados demonstram uma dispersão significativa das remunerações e indicam a necessidade de aprofundar a investigação salarial por departamento e cargo, buscando compreender os fatores que explicam essas diferenças.
Observe a representação da distribuição no gráfico abaixo:

![Histograma salário funcionários](graficos/query_01_histogrma_salario_funcionários.png)

### Salários por departamento

A análise dos salários por departamento revelou fataos interessantes na distribuição dos funcionários e na composição da remuneração da empresa.
O departamento Shipping concentra a maior quantidade de funcionários, representando 42,45% do quadro total. Mas sua participação na soma dos salários registrados é de apenas 22,85%, apresentando uma média salarial de 3.475,56.
Em contrapartida, o departamento Sales possui 32,08% dos funcionários, mas concentra 44,49% da soma dos salários, com média salarial de 8.955,88.
Outro ponto relevante identificado, foi no departamento Executive que apresenta a maior média salarial, de 19.333,33. Mas esse resultado deve ser interpretado considerando a quantidade reduzida de funcionários e a hierarquia dos cargos dentro de empresa.
Também foi observada uma diferença expressiva entre média e mediana no departamento Purchasing, indicando a necessidade de investigar a distribuição salarial entre seus cargos.
De maneira geral, os resultados demonstram que a distribuição dos salários não acompanha proporcionalmente a quantidade de funcionários em cada departamento. 
É possível observar a participação salarial dos em relação aos departamentos no gráfico abaixo:

![Participação salários departamento](graficos/query_01_participacao_salarios_departamento.png)

### Salários por cargo

A análise da distribuição salarial por cargo identificou diferenças relevantes na quantidade de funcionários e nos níveis de remuneração da organização.
O cargo Sales Representative apresenta a maior concentração de profissionais, com 29 funcionários, representando aproximadamente 27,36% do quadro total. Além disso, sua participação na soma dos salários registrados é de aproximadamente 35,58%.
Os cargos Shipping Clerk e Stock Clerk também apresentam alta concentração, com 20 funcionários cada. Entretanto, possuem médias salariais de 3.215,00 e 2.785,00, respectivamente.
Outro resultado importante foi identificado no cargo Programmer, que apresenta uma amplitude salarial de 4.800,00 entre o menor e o maior salário registrado. Isso pode demonstrar a existência de variações de remuneração entre funcionários que exercem a mesma função.
De modo geral, a análise demonstra que a quantidade de funcionários e os níveis de remuneração variam significativamente entre os cargos. 
Como limitação, cargos com apenas um funcionário não permitem avaliar a dispersão salarial entre profissionais da mesma função.

###  Cruzamento cargos X departamentos

O cruzamento entre departamentos e cargos permitiu compreender melhor a estrutura organizacional da empresa e identificar como os funcionários estão distribuídos entre as diferentes funções.
O departamento Sales apresenta concentração significativa no cargo de Sales Representative, que reúne 29 dos 34 funcionários da área.
Em Shipping, foram identificados 45 funcionários distribuídos entre Shipping Clerk, Stock Clerk e Stock Manager. Os dois primeiros cargos concentram aproximadamente a maior parte dos funcionários.
Também foram observadas diferenças expressivas entre as remunerações dos cargos dentro dos departamentos Purchasing e Finance, especialmente nas comparações entre funções operacionais e gerenciais.
No departamento IT, o cargo Programmer apresentou uma amplitude salarial de 4.800,00, indicando diferenças de remuneração entre funcionários que exercem a mesma função.
Os resutltados, demonstram que a composição dos cargos possui influência importante na distribuição salarial dos departamentos. Também foi identificado que cada cargo está associado a apenas um departamento na base analisada, limitando comparações entre departamentos para uma mesma função.

### Contrataçoes durante dos anos

A análise do histórico de admissões identificou 2015 como o ano com maior volume de contratações, concentrando aproximadamente 27,36% dos registros da base.
Também foi observado que 2015 e 2016, juntos, representam metade dos funcionários analisados, indicando uma concentração de admissões nesse período.
Na análise por cargo, Sales Representative apresentou a maior frequência, seguido por Shipping Clerk e Stock Clerk.
Os resultados permitem compreender melhor o histórico de admissões e a composição da força de trabalho, oferecendo informações relevantes para investigações de dimensionamento de equipes e planejamento de Recursos Humanos.

## ETAPA 03 - ANALISE EXPLORATÓRIA DOS DADOS QUERY_02.CSV