
## PROJETO FINAL ANALISE EXPLORAÓRIA DE DADOS 

**Aluno:** Michael Thomazoni do Espirito Santo  **Turma:** Visalização de Dados e Bussiness Inteligence T4

# OBJETIVOS 

Neste projeto o obejtivo e organizar a e analisar dados e transformá-los em analises que gerem insgihts, para entender as seguintes situações:

1. Entender melhor a distribuição dos salários entre cargos e departamentos.
2. Mapear a distribuição geográfica dos funcionários e os padrões de remuneração por região, país e cidade.


# BASE DE DADOS 

|TABELA | O QUE GUARDA | FATO OU DIMENSÃO |
|---| ---|---|
|**HR.EMPLOYEES**| dados cadastrais, data de admissão, salário e chaves de relacionamento dos funcionários| FATO | 
|**HR.DEPARTMENTS**| identificação e nomes dos departamentos e suas localidades| DIMENSÃO |
| **HR.JOBS**| títulos dos cargos e faixas salariais mínima e máxima | DIMENSÃO |
|**HR.LOCATIONS**| endereços, cidades e estados/províncias das unidades| DIMENSÃO|
|**HR.COUNTRIES**| países vinculados às localidades|DIMENSÃO|
|**HR.REGIONS**| macro-regiões geográficas|DIMENSÃO|
|**HR.JOB_HISTORY**| Registros históricos de alterações de cargo e departamento ao longo do tempo|FATO|

# PROBLEMA A SER RESOLVIDO:

A equipe de análise foi chamada para estudar os dados de RH da empresa, com foco em funcionários, cargos, departamentos, 
salários e distribuição geográfica. O objetivo é entender melhor a distribuição dos salários, 
a relação entre cargos e departamentos e os padrões de remuneração por região.

## ETAPA 01

**Extraçao de dados do banco de dados FreeSql**

A equipe de RH precisa das seguintes informações:

# Query 1 — Salário por Departamento e Cargo: 
Objetivo: analisar a distribuição de salários por departamento e cargo. 
Relacionamento sugerido: EMPLOYEES com LEFT JOIN em DEPARTMENTS e JOBS.

# Query 2 — Funcionários por Região (com localização)
Objetivo: analisar salários e distribuição geográfica (Cidade, Estado ou País).
Relacionamento sugerido: EMPLOYEES com LEFT JOIN em DEPARTMENTS, LOCATIONS, COUNTRIES e REGIONS.
