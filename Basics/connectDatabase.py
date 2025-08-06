# pip install create_engine
# pip install pymysql
from sqlalchemy import create_engine
import pandas as pd
mysql_conn = create_engine('mysql+pymysql://root:Admin%4020251977@localhost:3306/practice_db', echo=True)
print("Hi")
sql_query = """select * from emp"""
df = pd.read_sql(sql_query, con=mysql_conn)
print(df)