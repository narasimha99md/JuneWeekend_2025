# pip install create_engine
# pip install pymysql
# pip install cx_Oracle

from sqlalchemy import create_engine
import pandas as pd
import cx_Oracle
import oracledb

oracle_conn = create_engine("oracle+cx_oracle://system:Admin12345@localhost:1521/xe")
#oracle_conn = create_engine("oracle+oracledb://system:Admin12345@localhost:1521/xe")
print("Hi")
sql_query = """select * from emp"""
df = pd.read_sql(sql_query, oracle_conn)
print(df)