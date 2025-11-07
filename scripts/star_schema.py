import pyodbc
import os
import logging
from dotenv import load_dotenv

import yaml

import pandas as pd
from utils import MAPPING

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)

def get_sqlserver_connection():
    load_dotenv()
    
    user = os.getenv("CREDENCIAL")
    password = os.getenv("SENHA")

    try:
        conn_str = (
            "DRIVER={ODBC Driver 18 for SQL Server};"
            "SERVER=localhost,1433;"
            "DATABASE=healt;"
            f"UID={user};"
            f"PWD={password};"
            "TrustServerCertificate=yes;"
            "Encrypt=yes;"
        )
        conn = pyodbc.connect(conn_str)
        logger.info("Conexão com SQL Server estabelecida com sucesso.")
        return conn
    except Exception as e:
        logger.error(f"Erro ao conectar no SQL Server: {e}")
        raise

def map_data_type(dtype):

    mapping = {
        'integer': 'INT',
        'varchar': 'VARCHAR(255)',
        'boolean': 'BIT',
        'numeric': 'DECIMAL(10,2)',
        'timestamp': 'DATETIME'
    }
    return mapping.get(dtype, dtype)

def ensure_database_exists():
    load_dotenv()
    user = os.getenv("CREDENCIAL")
    password = os.getenv("SENHA")

    try:
        # Conecta ao servidor sem especificar o banco
        conn_str = (
            "DRIVER={ODBC Driver 18 for SQL Server};"
            "SERVER=localhost,1433;"
            f"UID={user};"
            f"PWD={password};"
            "TrustServerCertificate=yes;"
            "Encrypt=no;"
        )
        conn = pyodbc.connect(conn_str, autocommit=True)
        cursor = conn.cursor()

        cursor.execute("""
        IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = 'ProjectSQLhealt')
        BEGIN
            CREATE DATABASE ProjectSQLhealt;
            PRINT 'Database ProjectSQLhealt created successfully.';
        END
        ELSE
        BEGIN
            PRINT 'Database ProjectSQLhealt already exists.';
        END
        """)

        cursor.close()
        conn.close()
        logger.info("Banco de dados verificado/criado com sucesso.")
    except Exception as e:
        logger.error(f"Erro ao verificar/criar banco de dados: {e}")
        raise

def create_star_schema():
    """
    Função orquestradora para criação do banco, schema e carga dos dados.
    """
    try:
        from pathlib import Path

        yaml_path = Path("sql/schema.yaml")
        if not yaml_path.exists():
            logger.error(f"Arquivo YAML de schema não encontrado em {yaml_path}")
            return

        ensure_database_exists()

        logger.info("Criando schema no SQL Server a partir do arquivo YAML.")
        create_tables_from_yaml(yaml_path)

        logger.info("Carregando dados curados para o SQL Server.")
        load_curated_data(load_table)

        logger.info("Processo de criação do Star Schema concluído com sucesso.")
    
    except Exception as e:
        logger.error(f"Falha ao criar o Star Schema: {e}")

def create_tables_from_yaml(yaml_path):
    conn = get_sqlserver_connection()
    cursor = conn.cursor()

    with open(yaml_path, 'r') as f:
        schema = yaml.safe_load(f)

    for model in schema.get('models', []):
        table_name = model['name']
        columns = model.get('columns', [])

        ddl_cols = [f"[{col['name']}] {map_data_type(col['data_type'])}" for col in columns]
        ddl = f"IF OBJECT_ID('{table_name}', 'U') IS NOT NULL DROP TABLE {table_name}; " \
              f"CREATE TABLE {table_name} ({', '.join(ddl_cols)});"

        try:
            cursor.execute(ddl)
            logger.info(f"Tabela criada com sucesso: {table_name}")
        except Exception as e:
            logger.error(f"Erro ao criar tabela {table_name}: {e}")

    conn.commit()
    cursor.close()
    conn.close()
    logger.info("Criação de schema concluída.")

def load_table(conn, table_name, df):
    cursor = conn.cursor()
    cursor.fast_executemany = True

    cols = ", ".join(df.columns)
    placeholders = ", ".join(["?" for _ in df.columns])
    query = f"INSERT INTO {table_name} ({cols}) VALUES ({placeholders})"

    try:
        cursor.executemany(query, df.values.tolist())
        conn.commit()
        logger.info(f"{len(df)} registros inseridos em {table_name}")
    except Exception as e:
        logger.error(f"Erro ao inserir dados em {table_name}: {e}")
        conn.rollback()
    finally:
        cursor.close()

def load_curated_data(load_table):
    conn = None
    try:
        conn = get_sqlserver_connection()

        for table, path in MAPPING.items():
            try:
                logger.info(f"Lendo arquivo: {path}")
                df = pd.read_csv(path)

                logger.info(f"Carregando dados para tabela '{table}' ({len(df)} registros)")
                load_table(conn, table, df)

            except FileNotFoundError:
                logger.warning(f"Arquivo não encontrado: {path}")
            except pd.errors.EmptyDataError:
                logger.warning(f"Arquivo vazio: {path}")
            except Exception as e:
                logger.error(f"Erro ao processar '{table}' ({path}): {e}")

        logger.info("Carga dos dados curated concluída com sucesso.")

    except Exception as e:
        logger.critical(f"Falha ao iniciar conexão com o banco: {e}")

    finally:
        if conn:
            conn.close()
            logger.info("Conexão com o SQL Server encerrada.")