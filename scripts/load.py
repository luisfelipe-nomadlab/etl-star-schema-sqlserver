import pandas as pd
import requests
import logging
from pathlib import Path
from utils import PATHS, FILES

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)

def extract_data_with_requests(url: str, filename: str) -> None:
    Path(filename).parent.mkdir(parents=True, exist_ok=True) 
    response = requests.get(url, timeout=10)
    response.raise_for_status()  
    with open(filename, "wb") as f:
        f.write(response.content)
    logger.info(f"Arquivo '{filename}' baixado com sucesso de {url}.")

def load_csv() -> dict:
    logger.info("Iniciando carregamento dos datasets...")
    for url, filename in PATHS:
        try:
            extract_data_with_requests(url, filename)
        except requests.exceptions.RequestException as e:
            logger.error(f"Erro ao baixar '{url}': {e}")

def to_load_data() -> dict:
    dataframes = {}
    for file in FILES:
        try:
            df = pd.read_csv(file, on_bad_lines='skip', encoding='utf-8')
            dataframes[Path(file).stem] = df
            logger.info(f"Arquivo '{file}' carregado em DataFrame ({df.shape[0]} linhas).")
        except FileNotFoundError:
            logger.error(f"Arquivo '{file}' não encontrado. Execute 'load_csv()' primeiro.")
        except Exception as e:
            logger.error(f"Erro ao carregar '{file}': {e}")
    return dataframes
