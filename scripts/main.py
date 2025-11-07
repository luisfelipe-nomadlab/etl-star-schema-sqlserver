import logging
from load import load_csv, to_load_data, save_curated_data
from analytics import pre_processing
from engeeniering import data_engineering
from star_schema import create_star_schema

# Configuração de logging global
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)


def run_star_schema():
    """
    Função dedicada à criação e carga do Star Schema no SQL Server.
    Inclui a verificação/criação do banco, geração das tabelas e carga dos dados curados.
    """
    logger.info("=" * 60)
    logger.info("Iniciando criação e carga do Star Schema no SQL Server.")

    try:
        create_star_schema()
        logger.info("Star Schema criado e carregado com sucesso no SQL Server.")
    except Exception as e:
        logger.critical(f"Falha ao criar o Star Schema: {e}", exc_info=True)
        raise


def main():
    """
    Função principal que orquestra as etapas de extração, carregamento,
    perfilamento, engenharia e persistência de dados.
    """
    logger.info("--- Pipeline em execução ---")

    # 1. Extração (Acessando Repositório)
    logger.info("=" * 60)
    logger.info("1. Acessando repositório de dados.")
    load_csv()
    logger.info("Extração concluída.")

    # 2. Carregamento (Loading DataSets)
    logger.info("=" * 60)
    logger.info("2. Carregando datasets.")
    dataframes_dict = to_load_data()

    if not dataframes_dict:
        logger.error("Nenhum DataFrame foi carregado. Finalizando pipeline.")
        return

    logger.info("Carregamento concluído. DataSets carregados: %s", list(dataframes_dict.keys()))

    # 3. Data Profiling
    logger.info("=" * 60)
    logger.info("3. Data Profiling.")
    profiling_results = pre_processing(dataframes_dict)

    # 4. Engenharia de Dados
    logger.info("=" * 60)
    logger.info("4. Engenharia de Dados.")
    dfs_clean = data_engineering(dataframes_dict)

    if not isinstance(dfs_clean, tuple) or any(df is None for df in dfs_clean):
        logger.error("A Engenharia de Dados falhou ou retornou DataFrames nulos. Finalizando pipeline.")
        return

    if any(df.empty for df in dfs_clean):
        logger.warning("Pelo menos um DataFrame processado está vazio (0 linhas).")

    # 5. Persistência dos Dados Curados
    logger.info("=" * 60)
    logger.info("5. Persistência dos dados curados.")
    save_curated_data(dfs_clean)

    # 6. Criação e carga do Star Schema no SQL Server
    logger.info("=" * 60)
    logger.info("6. Criação e carga do Star Schema no SQL Server.")
    run_star_schema()

    logger.info("--- Pipeline de processamento e carga concluído com sucesso ---")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logger.critical(f"Ocorreu um erro fatal no pipeline: {e}", exc_info=True)
