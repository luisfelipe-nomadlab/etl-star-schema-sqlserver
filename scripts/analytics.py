import pandas as pd
import numpy as np
from typing import Dict
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler()]
)

logger = logging.getLogger(__name__)

def pre_processing(dataframes: Dict[str, pd.DataFrame]) -> Dict[str, dict]:
    """
    Executa uma análise de perfilamento de dados (data profiling)
    em um dicionário de DataFrames.
    """
    resultados = {}

    for name, df in dataframes.items():

        colunas_numericas = df.select_dtypes(exclude=["object"]).columns.tolist()
        colunas_categoricas = df.select_dtypes(include=["object"]).columns.tolist()

        resultados[name] = {
            "colunas_lista": df.columns,
            "Total_linhas": df.shape[0],
            "Total_colunas": df.shape[1],

            "colunas_numericas": colunas_numericas,
            "colunas_categoricas": colunas_categoricas,

            "Total_duplicados": df.duplicated().sum(),
            "Total_nulos": df.isnull().sum().sum(),

            "colunas_com_nulos": df.columns[df.isnull().any()],

            "cardinalidade_por_coluna": df.nunique()
        }

        logger.info(f"Profiling do data-set: '{name}':\n{resultados[name]}")
        
    logger.info("Profiling de todos os datasets concluído.")
    return resultados