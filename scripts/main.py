import logging

from load import load_csv, to_load_data
from analytics import pre_processing

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)

def main():
    """
    Função principal que orquestra as etapas de
    extração, carregamento e perfilamento de dados.
    """
    logger.info("--- Iniciando pipeline de processamento de dados ---")

    logger.info("="*60)
    logger.info("1. Acessando repositorio de dados.")
    load_csv() 
    logger.info("Extração concluída.")

    logger.info("="*60)
    logger.info("2.Carregando dos dasets.")
    dataframes_dict = to_load_data()
    
    if not dataframes_dict:
        logger.error("Nenhum DataFrame foi carregado. Finalizando pipeline.")
        return

    logger.info("Carregamento concluído. DataSets carregados: %s", list(dataframes_dict.keys()))

    logger.info("="*60)
    logger.info("3. Data Profiling.")
    profiling_results = pre_processing(dataframes_dict)
    
    logger.info("--- Pipeline de processamento de dados concluído com sucesso ---")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logger.critical(f"Ocorreu um erro fatal no pipeline: {e}", exc_info=True)