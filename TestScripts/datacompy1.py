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

def test_supplier_data_extraction():
    import datacompy

    df_expected = pd.read_json("TestData/supplier.json")
    query_actual = """select * from supplier_data"""
    df_actual = pd.read_sql(query_actual, mysql_engine)

    compare = datacompy.Compare(
        df_expected,
        df_actual,
        join_columns=["supplier_id"],   # Replace with your table's PK
        df1_name="df_expected",
        df2_name="df_actual"
    )

    # Fail the test if they don't match
    assert compare.matches(), compare.report()

test_supplier_data_extraction()
