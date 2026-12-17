<h1 align="center">EduPulse Analytics</h1>

<p align="center">
  <strong>Análise educacional · Engenharia de dados · Dashboard interativo</strong>
</p>

<p align="center">
  <img alt="Python 3.11 e 3.12" src="https://img.shields.io/badge/Python-3.11%20%7C%203.12-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white">
  <img alt="Pandas" src="https://img.shields.io/badge/Pandas-2.2.3-150458?style=flat-square&amp;logo=pandas&amp;logoColor=white">
  <img alt="NumPy" src="https://img.shields.io/badge/NumPy-2.3.5-013243?style=flat-square&amp;logo=numpy&amp;logoColor=white">
  <img alt="SQLite" src="https://img.shields.io/badge/SQLite-Database-003B57?style=flat-square&amp;logo=sqlite&amp;logoColor=white">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-Dashboard-F7DF1E?style=flat-square&amp;logo=javascript&amp;logoColor=black">
  <a href="https://github.com/vickSil/edupulse-analytics/actions/workflows/ci.yml"><img alt="Status da integração contínua" src="https://github.com/vickSil/edupulse-analytics/actions/workflows/ci.yml/badge.svg"></a>
</p>

<p align="center">
  <a href="#8-instalação-e-execução">Executar projeto</a> ·
  <a href="outputs/dashboard.html">Arquivo do dashboard</a> ·
  <a href="notebook.ipynb">Notebook</a> ·
  <a href="https://github.com/vickSil/edupulse-analytics/actions">Testes e CI</a>
</p>

Pipeline reproduzível de análise de dados educacionais, construído com Python, Pandas e SQLite. O sistema transforma dados brutos em indicadores de frequência, entregas e desempenho, com visualização interativa, filtros e exportação CSV.

## Visão geral

<table>
  <tr>
    <td align="center" width="25%"><h2>1.200</h2>Estudantes simulados</td>
    <td align="center" width="25%"><h2>4.800</h2>Registros tratados</td>
    <td align="center" width="25%"><h2>82,58%</h2>Frequência geral</td>
    <td align="center" width="25%"><h2>85,54%</h2>Taxa de entregas</td>
  </tr>
</table>

> [!NOTE]
> A base contém dados sintéticos. Os resultados demonstram a execução do pipeline e não representam estudantes reais nem impacto pedagógico comprovado.

### Visualizações do projeto

<p align="center">
  <img src="outputs/dashboard.png" alt="Gráficos de entregas por trilha e distribuição de notas válidas" width="100%">
</p>

<p align="center"><em>Exportação estática dos indicadores, gerada com Matplotlib e Seaborn.</em></p>

<!-- Quando houver uma captura real do painel interativo publicada no repositório, inserir acima da imagem estática:
![Dashboard interativo do EduPulse](outputs/dashboard-preview.png)
-->

O **painel interativo** inclui indicadores dinâmicos, filtros por trilha, turma e semana, evolução semanal, distribuição das notas e exportação dos dados filtrados.

**[Ver arquivo do dashboard](outputs/dashboard.html)** — baixe o HTML pelo GitHub e abra-o no navegador para utilizar os filtros sem instalar dependências. O GitHub exibe o código do arquivo HTML; uma demonstração online direta poderá ser disponibilizada via GitHub Pages.

<!-- Após confirmar a publicação no GitHub Pages, incluir aqui o URL real da demonstração. -->

## Sumário

- [Problema e objetivos](#1-problema-e-objetivos)
- [Stack tecnológica](#2-stack-tecnológica)
- [Arquitetura e pipeline](#3-arquitetura-e-pipeline)
- [Modelagem relacional](#4-modelagem-relacional)
- [Indicadores e visualizações](#5-indicadores-e-visualizações)
- [Resultados do experimento](#6-resultados-do-experimento-reproduzível)
- [Estrutura do repositório](#7-estrutura-do-repositório)
- [Instalação e execução](#8-instalação-e-execução)
- [Testes e integração contínua](#9-testes-e-integração-contínua)
- [Decisões técnicas e limitações](#10-decisões-técnicas-e-limitações)
- [Transparência e aplicação pedagógica](#11-transparência-e-aplicação-pedagógica)

## 1. Problema e objetivos

Em contextos de formação, indicadores de presença, participação e notas podem estar dispersos em planilhas ou registros de atividades. O EduPulse reúne essas informações em um fluxo reproduzível, permitindo estudar questões como:

- Qual trilha apresenta maior frequência ou taxa de entrega?
- Como esses indicadores evoluem ao longo das semanas?
- Como se distribuem as notas válidas de cada grupo?
- Quantos registros foram removidos ou tratados por inconsistências?

O objetivo é demonstrar uma solução de análise exploratória que apoie a leitura dos indicadores por mentores e equipes pedagógicas, sem automatizar decisões sobre estudantes.

## 2. Stack tecnológica

| Camada | Tecnologia | Responsabilidade |
|---|---|---|
| Geração | NumPy | Simulação determinística e operações vetorizadas |
| Processamento | Pandas | DataFrames, deduplicação, conversão de tipos e junções |
| Persistência | SQLite / sqlite3 | Modelo relacional, transações e integridade referencial |
| Consultas | SQL | JOIN, GROUP BY, AVG, COUNT e agregações |
| Visualização estática | Matplotlib / Seaborn | Gráficos de barras e boxplot |
| Dashboard | HTML, CSS, JavaScript e Canvas | Filtros, indicadores e gráficos interativos, sem servidor |
| Análise exploratória | Jupyter Notebook | Inspeção de dados, estatística descritiva e prática guiada |
| Qualidade | unittest / GitHub Actions | Testes e pipeline de integração contínua configurado |

As dependências Python estão fixadas em [requirements.txt](requirements.txt).

## 3. Arquitetura e pipeline

```mermaid
flowchart TD
    A["NumPy: geração sintética"] --> B["Pandas: DataFrames brutos"]
    B --> C["CSV de origem"]
    B --> D["Validação, deduplicação e tratamento de notas"]
    D --> E["SQLite: students e activity"]
    E --> F["SQL: JOIN e agregações"]
    F --> G["CSV por trilha"]
    F --> H["Matplotlib / Seaborn"]
    D --> I["Junção Pandas e serialização JSON"]
    I --> J["Dashboard HTML e JavaScript"]
    D --> K["Métricas de qualidade"]
    K --> J
```

O ponto de entrada é [main.py](main.py), que executa o fluxo completo. A responsabilidade pelo processamento e pela persistência está em [src/analytics.py](src/analytics.py); a camada de apresentação é implementada em [src/dashboard.py](src/dashboard.py) e [src/dashboard_template.html](src/dashboard_template.html).

### 3.1. Extração e geração sintética

A função `generate(n=1200, seed=42)` cria 1.200 identificadores fictícios, distribuídos em três trilhas (Python, Dados e IA) e três turmas (A, B e C). Cada estudante possui quatro registros semanais de atividade.

- Presença e entrega são geradas por distribuições binomiais.
- Notas são geradas a partir de uma distribuição normal condicionada à presença e limitadas à escala de 0 a 100.
- A geração utiliza uma semente fixa, permitindo reproduzir o experimento com as mesmas versões de bibliotecas.
- São inseridas intencionalmente 12 duplicatas e uma nota fora da faixa para exercitar o tratamento.

Os CSVs brutos são exportados para auditoria; o pipeline de demonstração processa os DataFrames gerados em memória, sem depender da leitura de um CSV externo.

### 3.2. Transformação e regras de qualidade

A função `clean(events)`:

1. Verifica as colunas obrigatórias e lança `ValueError` se houver ausência.
2. Remove duplicatas usando a chave composta `student_id, week`, preservando a primeira ocorrência.
3. Converte as notas para valores numéricos com `pd.to_numeric(..., errors="coerce")`.
4. Substitui notas fora de 0 a 100 por valores ausentes.
5. Preserva valores ausentes em vez de imputar zero.

A entrada bruta contém 4.812 linhas. Após a deduplicação, são mantidos 4.800 registros. Entre eles, 4.105 possuem notas válidas e 695 têm nota ausente.

### 3.3. Persistência e integridade

A função `summarize(learners, events, db)` recria as tabelas SQLite em cada execução e realiza inserções parametrizadas com `executemany()`.

A integridade referencial é habilitada com `PRAGMA foreign_keys=ON`. O bloco de contexto da conexão gerencia a transação das inserções, enquanto `contextlib.closing` garante seu fechamento explícito, evitando manter o arquivo do banco bloqueado no Windows.

A implementação é orientada à reprodução local, não a cargas incrementais nem a concorrência de múltiplos escritores.

### 3.4. Camada de apresentação

O dashboard utiliza uma junção Pandas entre atividades e estudantes, validada como **many-to-one**, e transforma o resultado em JSON compacto. Notas ausentes são serializadas como `null`.

O JSON é incorporado ao HTML gerado, evitando chamadas a APIs ou dependências externas. O JavaScript filtra o conjunto limpo e recalcula os indicadores no navegador.

## 4. Modelagem relacional

### Diagrama entidade-relacionamento

```mermaid
erDiagram
    STUDENTS ||--o{ ACTIVITY : possui
    STUDENTS {
        INTEGER student_id PK
        TEXT track
        TEXT cohort
    }
    ACTIVITY {
        INTEGER student_id PK, FK
        INTEGER week PK
        INTEGER attendance
        REAL score
        INTEGER submitted
    }
```

A granularidade de `activity` é **uma atividade por estudante e semana**. O relacionamento é 1:N, e a chave primária composta impede a duplicação dessa combinação.

| Tabela | Coluna | Tipo | Semântica |
|---|---|---|---|
| students | student_id | INTEGER PK | Identificador fictício único |
| students | track | TEXT | Trilha formativa |
| students | cohort | TEXT | Turma |
| activity | student_id | INTEGER PK/FK | Referência ao estudante |
| activity | week | INTEGER PK | Semana de 1 a 4 |
| activity | attendance | INTEGER | Presença (1) / ausência (0) |
| activity | submitted | INTEGER | Entrega (1) / não entrega (0) |
| activity | score | REAL/NULL | Nota válida de 0 a 100 ou ausente |

### Exemplo de consulta analítica

```sql
SELECT
    s.track,
    COUNT(*) AS activities,
    ROUND(100 * AVG(a.attendance), 2) AS attendance_pct,
    ROUND(100 * AVG(a.submitted), 2) AS submission_pct,
    ROUND(AVG(a.score), 2) AS mean_score
FROM students s
JOIN activity a USING (student_id)
GROUP BY s.track
ORDER BY s.track;
```

A consulta agrega os registros de atividade por trilha. Como presença e entrega são variáveis binárias, sua média multiplicada por 100 equivale à taxa percentual. A função `AVG(score)` desconsidera notas nulas.

Outras consultas, incluindo a evolução semanal de entregas, estão em [sql/queries.sql](sql/queries.sql).

## 5. Indicadores e visualizações

| Indicador | Regra de cálculo |
|---|---|
| Estudantes | Contagem de identificadores distintos no recorte |
| Frequência (%) | 100 × presenças / registros |
| Entregas (%) | 100 × atividades entregues / registros |
| Nota média | Soma das notas válidas / quantidade de notas válidas |
| Duplicidades removidas | Registros brutos − registros tratados |

O [dashboard interativo](outputs/dashboard.html) oferece:

- Filtros combináveis por trilha, turma e semana.
- Cards de indicadores recalculados sobre o recorte selecionado.
- Gráfico de evolução semanal de frequência e entregas.
- Comparação de taxas por trilha, tabela de desempenho e histograma.
- Indicadores de qualidade referentes à base completa, independentes dos filtros.
- Limpeza de filtros e exportação do recorte em CSV.

O pipeline também gera um gráfico estático com barras de entregas e boxplot de notas, útil para relatórios e comunicação de resultados.

## 6. Resultados do experimento reproduzível

Resultados da execução com os parâmetros padrão:

| Métrica | Resultado |
|---|---:|
| Estudantes fictícios | 1.200 |
| Registros brutos | 4.812 |
| Registros tratados | 4.800 |
| Duplicatas removidas | 12 |
| Notas válidas | 4.105 |
| Notas ausentes após tratamento | 695 |
| Frequência geral | 82,58% |
| Taxa geral de entregas | 85,54% |

### Comparação por trilha

| Trilha | Registros | Frequência | Entregas | Nota média |
|---|---:|---:|---:|---:|
| Dados | 1.600 | 80,44% | 85,50% | 77,23 |
| IA | 1.624 | 82,70% | 86,02% | 77,69 |
| Python | 1.576 | 84,64% | 85,09% | 77,47 |

Nesse universo simulado, Python apresenta a maior frequência e IA a maior taxa de entregas. Essas diferenças são descritivas; os dados foram gerados artificialmente e não permitem inferir qualidade de ensino, causalidade ou risco acadêmico de estudantes reais.

Os resultados completos estão em [outputs/metrics.json](outputs/metrics.json) e [outputs/by_track.csv](outputs/by_track.csv).

## 7. Estrutura do repositório

```text
edupulse-analytics/
├── .github/workflows/ci.yml
├── data/
│   ├── students.csv
│   └── activity_raw.csv
├── outputs/
│   ├── education.sqlite
│   ├── by_track.csv
│   ├── metrics.json
│   ├── dashboard.png
│   └── dashboard.html
├── sql/
│   └── queries.sql
├── src/
│   ├── analytics.py
│   ├── dashboard.py
│   └── dashboard_template.html
├── tests/
│   └── test_analytics.py
├── .gitignore
├── main.py
├── notebook.ipynb
├── README.md
└── requirements.txt
```

## 8. Instalação e execução

### Pré-requisitos

- Python 3.11 ou 3.12 recomendado.
- Git (para clonar o repositório).
- VS Code ou outro editor de código.
- Extensões Python e Jupyter para executar o notebook no VS Code.

Após baixar ou clonar o repositório, acesse a pasta que contém `main.py`.

**Windows / PowerShell**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

Se utilizar Python 3.12, substitua `py -3.11` por `py -3.12`. Também é possível executar diretamente `.\.venv\Scripts\python.exe` caso a ativação do PowerShell esteja bloqueada.

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

### Abrir o dashboard

No PowerShell:

```powershell
Invoke-Item .\outputs\dashboard.html
```

Em outros sistemas, abra `outputs/dashboard.html` diretamente no navegador. Não é necessário iniciar um servidor nem instalar Node.js.

### Executar o notebook

```powershell
python -m pip install ipykernel
```

Abra [notebook.ipynb](notebook.ipynb) pela interface Jupyter do VS Code, selecione o kernel `.venv` e execute as células a partir da raiz do projeto. O notebook demonstra geração, limpeza, estatística descritiva, consulta SQL e uma atividade de agregação semanal.

## 9. Testes e integração contínua

```powershell
python -m unittest discover -s tests -v
```

| Teste | Contrato verificado |
|---|---|
| test_clean | Deduplicação e faixa de notas válidas |
| test_schema | Erro quando uma coluna obrigatória está ausente |
| test_sql | Contagem agregada consistente com os registros limpos |
| test_connection_is_closed | Fechamento da conexão e exclusão do banco temporário |

Os quatro testes passaram na execução de referência em Python 3.12. O workflow em [.github/workflows/ci.yml](.github/workflows/ci.yml) configura Python, instala as dependências, executa os testes e regenera os artefatos em eventos de push e pull request.

A validação do navegador e a execução do CI no GitHub devem ser conferidas na publicação; os testes unitários Python não cobrem todos os comportamentos visuais.

## 10. Decisões técnicas e limitações

- **SQLite:** reduz a complexidade de infraestrutura e permite reproduzir consultas relacionais localmente.
- **Dados ausentes:** notas nulas são preservadas, evitando distorção artificial da média.
- **Semente fixa:** facilita reproduzir o cenário de demonstração.
- **HTML autônomo:** permite distribuir um painel interativo sem servidor; o custo é carregar a base inteira no navegador, o que limita a escala.
- **Validação:** o pipeline trata duplicidades, esquema obrigatório e faixa de notas; não implementa validação completa de todos os domínios, monitoramento de produção ou cargas incrementais.
- **Privacidade:** os dados são sintetizados. Uma aplicação real demandaria autorização, minimização de dados, controles de acesso e validação pedagógica.
- **Natureza analítica:** o sistema é descritivo, não um modelo preditivo de desempenho.

### Evoluções possíveis

- Importação e validação de fontes externas.
- Testes adicionais de domínio, integridade e interface.
- Persistência incremental e comparação de períodos.
- Backend com API e consultas paginadas para bases maiores.
- Indicadores por coorte e análise de tendências com dados autorizados.

## 11. Transparência e aplicação pedagógica

Protótipo demonstrativo com base inicial desenvolvida com assistência de IA, destinado a estudo, revisão e adaptação. Os resultados são métricas de execução local, sem alegações de uso em produção ou impacto comprovado sobre estudantes.

O notebook pode servir como material de prática para ensinar limpeza de dados, agregações e interpretação de indicadores, discutindo por que dados ausentes e simulações exigem cuidado na análise.

## English summary

EduPulse Analytics is an educational data analytics prototype built with Python, Pandas, NumPy and SQLite. It features a reproducible synthetic dataset, data cleaning, relational queries, descriptive statistics, an offline interactive dashboard and automated tests. Results describe a simulated population, not real students.
