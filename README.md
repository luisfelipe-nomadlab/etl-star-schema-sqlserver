# Health Analytics Star Schema

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![pandas](https://img.shields.io/badge/pandas-%23150458.svg?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![numpy](https://img.shields.io/badge/numpy-%23013243.svg?logo=numpy&logoColor=white)](https://numpy.org/)
[![matplotlib](https://img.shields.io/badge/matplotlib-%231572B6.svg?logo=plotly&logoColor=white)](https://matplotlib.org/)
[![sqlalchemy](https://img.shields.io/badge/sqlalchemy-%23D71F00.svg?logo=databricks&logoColor=white)](https://www.sqlalchemy.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-%23FA0F00.svg?logo=Jupyter&logoColor=white)](https://jupyter.org/)

---

## Descrição do Projeto

Repositório **Health Analytics Star Schema** tem como objetivo demonstrar **competências analíticas e de engenharia de dados** na construção de um pipeline completo — desde a exploração até a modelagem analítica em **Star Schema**.  
O projeto aborda o ciclo de dados com foco em **eficiência hospitalar**, **indicadores operacionais** e **insights estratégicos**.

> O código organiza dados brutos em estruturas curadas e relacionais otimizadas, transformando métricas dispersas em inteligência de negócio.

---


---

## Pipeline Analítico

O pipeline foi desenhado para **orquestrar o fluxo de dados** de forma rastreável e modular:

1. **Extração e Carga Inicial (`load.py`)**  
   - Lê arquivos CSV e cria DataFrames.  
   - Garante consistência dos tipos e nomes de colunas.  

2. **Profiling e Exploração Analítica (`analytics.py`)**  
   - Aplica funções como `explore_dataset()` para descrever dimensões, valores únicos, nulos e padrões de distribuição.  
   - Gera insights específicos por domínio: pacientes, serviços e equipe.

3. **Engenharia de Dados (`engeeniering.py`)**  
   - Cria variáveis derivadas como `stay`, `tax_admission`, `efficiency_ratio`, `age_group` e `nps`.  
   - Realiza padronização e enriquecimento de dados operacionais.

4. **Modelagem Dimensional (`star_schema.py`)**  
   - Implementa **modelo estrela (Star Schema)** no SQL Server, conectando **fato** e **dimensões**.  
   - Facilita consultas analíticas de alta performance.

5. **Insights e Relatórios (`notebooks/`)**  
   - Geração de dashboards e relatórios de inteligência:  
     - Utilização de leitos  
     - Taxa de recusa/admissão  
     - Eficiência operacional  
     - Correlação idade × satisfação  
     - Recomendação estratégica automática

---

## Metodologia: Star Schema

O **Star Schema** (ou Modelo Estrela) é uma arquitetura de dados amplamente usada em **Data Warehouses** para **análises rápidas e intuitivas**.  
Ele é composto por:

- **Tabela Fato:** contém as métricas quantitativas (ex.: taxa de ocupação, admissões, eficiência).
- **Tabelas Dimensão:** descrevem os contextos analíticos (ex.: tempo, paciente, serviço, equipe).

Essa estrutura reduz a complexidade de consultas e melhora o desempenho analítico ao permitir junções simples e eficientes entre fatos e dimensões.

---

## Competências Demonstradas

- **Engenharia de Dados:** limpeza, enriquecimento e modelagem de dados.  
- **Análise Exploratória:** inspeção de variáveis, outliers e padrões de comportamento.  
- **Business Analytics:** criação de indicadores estratégicos e recomendações automatizadas.  
- **Modelagem Dimensional:** implementação prática de **Star Schema** para uso analítico.  
- **Boas Práticas de Logging e Modularização** com `logging`, `try/except` e funções desacopladas.

---

## Principais Insights Gerados

- **Eficiência Operacional:** serviços com taxa de ocupação superior a 85% indicam gargalos de capacidade.  
- **Satisfação do Paciente:** variação moderada entre serviços sugere padrões distintos de experiência.  
- **Correlação Idade–Satisfação:** relação levemente negativa, implicando revisão da abordagem geriátrica.  
- **Capacidade de Crescimento:** setores com eficiência <60% possuem potencial de otimização processual.

---

## Bibliotecas Utilizadas

| Categoria | Bibliotecas |
|------------|--------------|
| **Manipulação de Dados** | `pandas`, `numpy` |
| **Visualização** | `matplotlib`, `seaborn` |
| **Modelagem e Conexão SQL** | `sqlalchemy`, `pyodbc` |
| **Machine Learning (opcional)** | `scikit-learn` |
| **Ambiente e Logging** | `logging`, `dotenv`, `os`, `sys` |

---

## Execução do Pipeline

```bash
# 1️. Ativar o ambiente virtual
venv\Scripts\activate

# 2️. Executar o pipeline completo
python main.py

# 3️. Ver logs e resultados no console
```

### Autor
**Luis Felipe – Data Analyst & Engineer**
**Foco em Engenharia de Dados, Análise Exploratória e Modelagem Analítica**
