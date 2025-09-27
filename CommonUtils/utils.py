import os.path

import pandas as pd
from sqlalchemy import create_engine
import oracledb
import logging
import pytest



# Oracle connection
#oracle_engine = create_engine("oracle+oracledb://SYSTEM:Admin12345@localhost:1521/xe")
# MySQL connection
#mysql_engine = create_engine("mysql+mysqlconnector://root:Admin%4020251977@localhost/caps_stg")

# MySQL connection via SQLAlchemy engine
#mysql_engine = create_engine(f"mysql+mysqlconnector://{mysql_user}:{mysql_password}@{mysql_host}:{mysql_port}/{mysql_database}")
# --- SQLAlchemy Engine for Oracle (for INSERTs/DDL) ---
#oracle_engine = create_engine(f"oracle+oracledb://{oracle_user}:{oracle_password}@{oracle_host}:{oracle_port}/{service_name}")

### below logging code will come from conftest.py ????

#### logging
logging.basicConfig(
    filename='Logs/logs_extraction.log',
    filemode='a',   # ✅ correct parameter (append mode)
    format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
    level=logging.INFO
    #level=logging.error
)
logger = logging.getLogger(__name__)


##########  fucntions
def verify_expected_file_data_vs_actual_db_data(file_path,file_type,db_query,db_engine):
    if file_type =="csv":
        df_expected = pd.read_csv(file_path)
    elif file_type == "json":
        df_expected = pd.read_json(file_path)
    elif file_type == "xml":
        df_expected = pd.read_xml(file_path, xpath = ".//item")
    else:
        raise ValueError(f"Un supported file format {file_type}")
    logger.info(f"df_expected data in the file is.. {df_expected}")
    df_actual = pd.read_sql(db_query, db_engine)
    logger.info(f"actual data in the db is.. {df_actual}")
    assert df_expected.equals(df_actual), f"Expected data in file path {file_path} not matching with DB query data {db_query}"


def verify_expected_db_data_vs_actual_db_data(db_query_expected, db_engine_expected,db_query_actual, db_engine_actual):
    df_expected = pd.read_sql(db_query_expected, db_engine_expected)
    logger.info(f"df_expected data in the db is.. {df_expected}")
    df_actual = pd.read_sql(db_query_actual, db_engine_actual)
    logger.info(f"actual data in the db is.. {df_actual}")
    assert df_expected.equals(
        df_actual), f"Expected data in DB query: {db_query_expected} not matching with Actual DB query : {db_query_actual}"

########### get data from Linux

########## S3 connectivity


########## Data quality chek functions
def check_file_size(file_path):
    try:
        if os.path.getsize(file_path) !=0:
            return True
        else:
            return False
    except Exception as e:
        logger.error(f"File {file_path} is zero byte file... {e}")

def check_duplicates_across_the_columns(file_path,file_type):
    try:
        if file_type == "csv":
            df = pd.read_csv(file_path)
        elif file_type == "json":
            df = pd.read_json(file_path)
        elif file_type == "xml":
            df = pd.read_xml(file_path, xpath=".//item")
        else:
            raise ValueError(f"Un supported file format {file_type}")
        logger.info(f"df_expected data in the file is.. {df}")
        if df.duplicated().any():
            return False
        else:
            return True
    except Exception as e:
        logger.error(f"Error while reading the file : {file_path} ... {e}")


def check_duplicates_specific_column(file_path,file_type,column_name):
    try:
        if file_type == "csv":
            df = pd.read_csv(file_path)
        elif file_type == "json":
            df = pd.read_json(file_path)
        elif file_type == "xml":
            df = pd.read_xml(file_path, xpath=".//item")
        else:
            raise ValueError(f"Un supported file format {file_type}")
        logger.info(f"df_expected data in the file is.. {df}")
        if df[column_name].duplicated().any():
            return False
        else:
            return True
    except Exception as e:
        logger.error(f"Error while reading the file : {file_path} ... {e}")

def check_for_null_values(file_path,file_type):
    try:
        if file_type == "csv":
            df = pd.read_csv(file_path)
        elif file_type == "json":
            df = pd.read_json(file_path)
        elif file_type == "xml":
            df = pd.read_xml(file_path, xpath=".//item")
        else:
            raise ValueError(f"Un supported file format {file_type}")
        logger.info(f"df_expected data in the file is.. {df}")
        if df.isnull().values.any():
            return False
        else:
            return True
    except Exception as e:
        logger.error(f"Error while reading the file : {file_path} ... {e}")