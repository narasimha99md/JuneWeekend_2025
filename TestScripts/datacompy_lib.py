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
    filename='Logs/extraction.log',
    filemode='a',   # ✅ correct parameter (append mode)
    format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
    level=logging.INFO
    #level=logging.error
)
logger = logging.getLogger(__name__)

########### Functions to extract

def test_DataExtracgtion_supplier_data_file_to_staging():
    logger.info(f"Test case execution for supplier data extraction has started...")
    df_expected = pd.read_json("TestData/supplier.json")
    query_actual = """select * from supplier_data"""
    df_actual = pd.read_sql(query_actual, mysql_engine)
     #print(df_actual)
     #print(df_expected)
    #assert df_actual.equals(df_expected),"Data extraction not working from supplier data"
    #logger.info(f"Test case execution for supplier data extraction has completed...")
    if df_actual.equals(df_expected):
        logger.info(f"Test case execution for supplier data extraction has completed...")
        import datacompy
        compare = datacompy.Compare(df_actual, df_expected, join_columns='supplier_id')
        # print(compare.report())
        logger.info(compare.report())
    else:
        import datacompy
        compare = datacompy.Compare(df_actual, df_expected, join_columns='supplier_id')
        #print(compare.report())
        logger.info(compare.report())
        pytest.fail("Failed ")
        
#test_DataExtracgtion_supplier_data_file_to_staging()