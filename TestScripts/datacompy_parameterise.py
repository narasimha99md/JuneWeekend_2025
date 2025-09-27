import os
import pandas as pd
import datacompy
import pytest
from sqlalchemy import create_engine
import oracledb

# Ensure directories exist
os.makedirs("Logs", exist_ok=True)
os.makedirs("Reports", exist_ok=True)

# DB connections
oracle_engine = create_engine("oracle+oracledb://SYSTEM:Admin12345@localhost:1521/xe")
mysql_engine = create_engine("mysql+mysqlconnector://root:Admin%4020251977@localhost/caps_stg")

# Parameterized test cases: (CSV file, Table name, Join keys)
test_cases = [
    ("TestData/sales_data.csv", "sales_data", ["id"]),
    ("TestData/supplier_data.csv", "supplier_data", ["supplier_id"]),
    ("TestData/product_data.csv", "product_data", ["product_id"]),
]

@pytest.mark.parametrize("csv_file, table_name, join_keys", test_cases)
def test_data_extraction(csv_file, table_name, join_keys, record_property):
    # Load expected (from CSV) and actual (from MySQL)
    df_expected = pd.read_csv(csv_file)
    df_actual = pd.read_sql(f"SELECT * FROM {table_name}", mysql_engine)

    # Compare using primary key(s)
    compare = datacompy.Compare(
        df_expected,
        df_actual,
        join_columns=join_keys,
        df1_name="Expected",
        df2_name="Actual",
        ignore_spaces=True,
        ignore_case=True,
    )

    # Attach mismatch report to pytest-html
    record_property(f"{table_name}_comparison", f"<pre>{compare.report()}</pre>")

    # Fail test if mismatch
    assert compare.matches(), f"Data mismatch in {table_name}! See report in HTML"


##### exec command
""" 
pytest .\TestScripts\test_Data_Extraction.py -v -s `
  --html=Reports/test_results.html --self-contained-html `
  --log-file=Logs/extraction.log --log-file-level=INFO --log-cli-level=INFO

"""