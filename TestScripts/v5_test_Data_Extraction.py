### below imports will come from conftest.py
'''
import pandas as pd
from sqlalchemy import create_engine
import oracledb
import logging
import pytest
'''
from CommonUtils.utils import *
from Configuration.config import *


# Oracle connection
#oracle_engine = create_engine("oracle+oracledb://SYSTEM:Admin12345@localhost:1521/xe")
# MySQL connection
#mysql_engine = create_engine("mysql+mysqlconnector://root:Admin%4020251977@localhost/caps_stg")

### below DB details come from conftest.py
'''
# MySQL connection via SQLAlchemy engine
mysql_engine = create_engine(f"mysql+mysqlconnector://{mysql_user}:{mysql_password}@{mysql_host}:{mysql_port}/{mysql_database}")
# --- SQLAlchemy Engine for Oracle (for INSERTs/DDL) ---
oracle_engine = create_engine(f"oracle+oracledb://{oracle_user}:{oracle_password}@{oracle_host}:{oracle_port}/{service_name}")
'''

### below logging code will come from conftest.py
'''
#### logging
logging.basicConfig(
    filename='Logs/logs_extraction.log',
    filemode='a',   # ✅ correct parameter (append mode)
    format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
    level=logging.INFO
    #level=logging.error
)
logger = logging.getLogger(__name__)
'''
########### Functions to extract

def test_DataExtraction_from_sales_date_fiel_to_staging(connect_to_mysql_database_staging):
    logger.info(f"Test case execution for sales data extraction has started...")
    try:

        file_path = "TestData/sales_data.csv"
        file_type = "csv"
        #db_engine = mysql_engine
        db_query = """select * from sales_data"""
        verify_expected_file_data_vs_actual_db_data(file_path,file_type,db_query,connect_to_mysql_database_staging)
    except Exception as e:
        logger.error(f"Test case execution for sales data extraction has failed... {e}")
        pytest.fail(f"Test case execution for sales data extraction has failed... ")
    logger.info(f"Test case execution for sales data extraction has completed...")


def test_DataExtracgtion_product_data_file_to_staging(connect_to_mysql_database_staging):
    logger.info(f"Test case execution for product data extraction has started...")
    try:
        file_path = "TestData/product_data.csv"
        file_type = "csv"
        #db_engine = mysql_engine
        db_query = """select * from product_data"""
        verify_expected_file_data_vs_actual_db_data(file_path, file_type, db_query, connect_to_mysql_database_staging)
    except Exception as e:
        logger.error(f"Test case execution for product data extraction has failed... {e}")
        pytest.fail(f"Test case execution for product data extraction has failed... ")
    logger.info(f"Test case execution for product data extraction has completed...")


def test_DataExtracgtion_supplier_data_file_to_staging(connect_to_mysql_database_staging):
    logger.info(f"Test case execution for supplier data extraction has started...")
    try:
        file_path = "TestData/supplier.json"
        file_type = "json"
        #db_engine = mysql_engine
        db_query = """select * from supplier_data"""
        verify_expected_file_data_vs_actual_db_data(file_path, file_type, db_query, connect_to_mysql_database_staging)
    except Exception as e:
        logger.error(f"Test case execution for supplier data extraction has failed... {e}")
        pytest.fail(f"Test case execution for supplier data extraction has failed... ")
    logger.info(f"Test case execution for supplier data extraction has completed...")

   
def test_DataExtracgtion_inventory_data_file_to_staging(connect_to_mysql_database_staging):
    logger.info(f"Test case execution for inventory data extraction has started...")
    try:

        file_path = "TestData/inventory.xml"
        file_type = "xml"
        #db_engine = mysql_engine
        db_query = """select * from inventory_data"""
        verify_expected_file_data_vs_actual_db_data(file_path, file_type, db_query, connect_to_mysql_database_staging)
    except Exception as e:
        logger.error(f"Test case execution for inventory data extraction has failed... {e}")
        pytest.fail(f"Test case execution for inventory data extraction has failed... ")
    logger.info(f"Test case execution for inventory data extraction has completed...")


def test_DataExtracgtion_from_oracle_stores_table_to_staging(connect_to_oracle_database,connect_to_mysql_database_staging):
    logger.info(f"Test case execution for stores data extraction has started...")
    try:
        db_query_expected = """SELECT * FROM store"""
        #db_engine_expected = oracle_engine
        db_query_actual = """SELECT * FROM staging_store"""
        #db_engine_actual = mysql_engine
        verify_expected_db_data_vs_actual_db_data(db_query_expected, connect_to_oracle_database,db_query_actual, connect_to_mysql_database_staging)
    except Exception as e:
        logger.error(f"Test case execution for stores data extraction has failed... {e}")
        pytest.fail(f"Test case execution for stores data extraction has failed... ")
    logger.info(f"Test case execution for stores data extraction has completed...")

'''
def test_DataExtracgtion_from_oracle_stores_table_to_staging():
    logger.info(f"Test case execution for stores data extraction has started...")
    try:
        db_query_expected = """SELECT * FROM store"""
        db_engine_expected = oracle_engine
        db_query_actual = """SELECT * FROM staging_store"""
        db_engine_actual = mysql_engine
        verify_expected_db_data_vs_actual_db_data(db_query_expected, db_engine_expected,db_query_actual, db_engine_actual)
    except Exception as e:
        logger.error(f"Test case execution for stores data extraction has failed... {e}")
        pytest.fail(f"Test case execution for stores data extraction has failed... ")
    logger.info(f"Test case execution for stores data extraction has completed...")
'''

### execute command from shell
    # pytest .\TestScripts\test_Data_Extraction.py -v -s
    # pytest .\TestScripts\test_Data_Extraction.py -v -s --html=Reports/test_results.html
    # pytest .\TestScripts\test_Data_Extraction.py -v -s --html=Reports/test_results.html --log-file=Logs/logs_extraction.log
""" 
pytest .\TestScripts\test_Data_Extraction.py -v -s `
   --html=Reports/test_results.html --self-contained-html `
   --log-file=Logs/logs_extraction.log --log-file-level=INFO `
   --log-cli-level=INFO
"""