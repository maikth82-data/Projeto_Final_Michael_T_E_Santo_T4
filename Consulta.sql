
## CONSULTAS SQL UTILIZADAS NO PROJETO 

-- Conhecendo a base de dados:

SELECT * 
from hr.REGIONS

SELECT *
from hr.EMPLOYEES

SELECT *
from hr.DEPARTAMENTS

SELECT *
from hr.JOBS

SELECT *
from hr.LOCATIONS

SELECT *
from hr.REGIONS 

SELECT *
from hr.JOB_HISTORY

-- Contado o número de empregados cadastrados:

SELECT COUNT(*) EMPLOYEE_ID
from hr.EMPLOYEES

-- Calculando o total e a média salarial 

SELECT 
    SUM(SALARY) AS total_salarial,
    ROUND(AVG(SALARY), 2) AS media_salarial
FROM hr.EMPLOYEES;

-- Verificando a quantide de de colaboradores por departamento:

SELECT
  COUNT(EMPLOYEE_ID) AS QUANT_COLAB,
  DEPARTMENT_NAME
FROM HR.EMPLOYEES
LEFT JOIN HR.DEPARTMENTS
  ON EMPLOYEES.DEPARTMENT_ID = DEPARTMENTS.DEPARTMENT_ID
GROUP BY DEPARTMENT_NAME
ORDER BY  QUANT_COLAB DESC;

-- Consultas realizadas para extração de dados:

--## Query 1 — Salário por Departamento e Cargo:

-- Objetivo: Extrair os dados salariais de cada funcionário associados ao seu respectivo departamento e cargo 
--(incluindo os limites mínimo e máximo previstos para a função), permitindo avaliar a distribuição e o enquadramento salarial por área.
-- Estratégia: Relacionamento da tabela `EMPLOYEES` com `DEPARTMENTS` e `JOBS` utilizando `LEFT JOIN`, com filtro `WHERE` 
-- simples para garantir registros válidos com departamento atribuído e salário positivo.

SELECT
    e.employee_id,
    e.first_name || ' ' || e.last_name AS nome_funcionario,
    d.department_id,
    NVL(d.department_name, 'Sem Departamento') AS departamento,
    j.job_id,
    j.job_title AS cargo,
    e.salary AS salario,
    j.min_salary AS salario_min_cargo,
    j.max_salary AS salario_max_cargo,
    TO_CHAR (e.hire_date, 'YYYY-MM-DD') AS data_admissao
FROM hr.employees e
LEFT JOIN hr.departments d
    ON e.department_id = d.department_id
LEFT JOIN hr.jobs j
    ON e.job_id = j.job_id
WHERE e.department_id IS NOT NULL
  AND e.salary > 0
ORDER BY
    d.department_name,
    j.job_title,
    e.salary DESC;

--Query 2 — Funcionários por Região (com Localização)
--Objetivo: Extrair a distribuição geográfica dos funcionários (cidade, estado/província, país) associada aos seus salários e departamentos, possibilitando a análise regional da folha de pagamento.
--Estratégia: Encadeamento de LEFT JOIN partindo de EMPLOYEES até REGIONS (passando por DEPARTMENTS, LOCATIONS e COUNTRIES), aplicando filtro WHERE simples para manter registros com região identificada.

SELECT
    e.employee_id,
    e.first_name || ' ' || e.last_name AS nome_funcionario,
    e.salary AS salario,
    d.department_name AS departamento,
    l.city AS cidade,
    l.state_province AS estado_provincia,
    c.country_name AS pais,
    r.region_name AS regiao
FROM hr.employees e
LEFT JOIN hr.departments d
    ON e.department_id = d.department_id
LEFT JOIN hr.locations l
    ON d.location_id = l.location_id
LEFT JOIN hr.countries c
    ON l.country_id = c.country_id
LEFT JOIN hr.regions r
    ON c.region_id = r.region_id
WHERE r.region_name IS NOT NULL
ORDER BY
    r.region_name,
    c.country_name,
    l.city,
    e.salary DESC;
