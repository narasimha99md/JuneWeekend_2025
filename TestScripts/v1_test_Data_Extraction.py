import pandas as pd
from sqlalchemy import create_engine
import oracledb
import logging
import pytest

# Oracle connection
oracle_engine = create_engine("oracle+oracledb://SYSTEM:Admin12345@localhost:1521/xe")
# MySQL connection
mysql_engine = create_engine("mysql+mysqlconnector://root:Admin%4020251977@localhost/caps_stg")

#### logging
logging.basicConfig(
    filename='Logs/logs_extraction.log',
    filemode='a',   # ✅ correct parameter (append mode)
    format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
    level=logging.INFO
    #level=logging.error
)
logger = logging.getLogger(__name__)

########### Functions to extract


def test_DataExtraction_from_sales_date_fiel_to_staging():
    logger.info(f"Test case execution for sales data extraction has started...")
    df_expected = pd.read_csv("TestData/sales_data.csv")
    query_actual = """select * from sales_data"""
    df_actual = pd.read_sql(query_actual,mysql_engine)
    #print(df_actual)
    #print(df_expected)
    assert df_actual.equals(df_expected),"Data extraction not working from sales_data"
    logger.info(f"Test case execution for sales data extraction has completed...")


def test_DataExtracgtion_product_data_file_to_staging():
    logger.info(f"Test case execution for product data extraction has started...")
    df_expected = pd.read_csv("TestData/product_data.csv")
    query_actual = """select * from product_data"""
    df_actual = pd.read_sql(query_actual, mysql_engine)
    # print(df_actual)
    # print(df_expected)
    assert df_actual.equals(df_expected), "Data extraction not working from sales_data"
    logger.info(f"Test case execution for product data extraction has completed...")

def test_DataExtracgtion_supplier_data_file_to_staging():
    logger.info(f"Test case execution for supplier data extraction has started...")
    df_expected = pd.read_json("TestData/supplier.json")
    query_actual = """select * from supplier_data"""
    df_actual = pd.read_sql(query_actual, mysql_engine)
     #print(df_actual)
     #print(df_expected)
    assert df_actual.equals(df_expected), "Data extraction not working from supplier data"
    logger.info(f"Test case execution for supplier data extraction has completed...")


def test_DataExtracgtion_inventory_data_file_to_staging():
    logger.info(f"Test case execution for inventory data extraction has started...")
    df_expected = pd.read_xml("TestData/inventory.xml", xpath = ".//item")
    query_actual = """select * from inventory_data"""
    df_actual = pd.read_sql(query_actual, mysql_engine)
     #print(df_actual)
     #print(df_expected)
    assert df_actual.equals(df_expected), "Data extraction not working from inventory data"
    logger.info(f"Test case execution for inventory data extraction has completed...")

def test_DataExtracgtion_from_oracle_stores_table_to_staging():
    logger.info(f"Test case execution for stores data from oracle extraction has started...")
    query_expected = "SELECT * FROM store"
    df_expected = pd.read_sql(query_expected, oracle_engine)
    query_actual = "SELECT * FROM staging_store"
    df_actual = pd.read_sql(query_actual, mysql_engine)
    #print(df_actual)
    #print(df_expected)
    assert df_actual.equals(df_expected),"Data extraction from stores file not happened correctly"
    logger.info(f"Test case execution for stores data from oracle extraction has started...")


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