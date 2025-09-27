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


@pytest.mark.usefixtures("record_property")  # enables pytest-html extras
def test_sales_data_extraction(record_property):
    # Load expected (from CSV) and actual (from MySQL)
    df_expected = pd.read_json("TestData/supplier.json")
    df_actual = pd.read_sql("SELECT * FROM supplier_data", mysql_engine)

    # Compare using primary key (replace 'id' with your actual PK column(s))
    compare = datacompy.Compare(
        df_expected,
        df_actual,
        join_columns=["supplier_id"],
        df1_name="Expected",
        df2_name="Actual",
        ignore_spaces=True,
        ignore_case=True,
    )

    # Always attach summary to HTML report
    record_property("Comparison Report", f"<pre>{compare.report()}</pre>")

    # Fail test if mismatch
    assert compare.matches(), "Data mismatch found! See comparison report in HTML"
