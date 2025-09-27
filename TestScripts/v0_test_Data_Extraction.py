import pandas as pd
from sqlalchemy import create_engine
import oracledb
import logging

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


def test_DataExtraction_from_sales_date_fiel_to_staging():
    df_expected = pd.read_csv("TestData/sales_data.csv")
    query_actual = """select * from sales_data"""
    df_actual = pd.read_sql(query_actual,mysql_engine)
    #print(df_actual)
    #print(df_expected)
    assert df_actual.equals(df_expected),"Data extraction not working from sales_data"


### execute command from shell
    # pytest .\TestScripts\test_Data_Extraction.py -v -s
    # pytest .\TestScripts\test_Data_Extraction.py -v -s --html=Reports/test_results.html
    # pytest .\TestScripts\test_Data_Extraction.py -v -s --html=Reports/test_results.html --log-file=Logs/logs_extraction.log


