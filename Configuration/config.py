# MySQL connection via SQLAlchemy engine
#mysql_engine = create_engine("mysql+mysqlconnector://mysql_user:mysql_password@mysql_host:mysql_port/mysql_database")
# --- SQLAlchemy Engine for Oracle (for INSERTs/DDL) ---
#oracle_engine = create_engine("oracle+oracledb://oracle_user:oracle_password@oracle_host:oracle_port/service_name")



# mysql database configuration
mysql_host = 'localhost'
mysql_port = '3306'
mysql_user = 'root'
mysql_password = 'Admin%4020251977'
mysql_database = 'caps_stg'
mysql_database_stag = 'caps_stg'
mysql_database_target = 'caps_edw'

# oracle database configuration
oracle_host = 'localhost'
oracle_port = '1521'
service_name = 'xe'
oracle_user = 'SYSTEM'
oracle_password = 'Admin12345'

##### Linux setup SSH connection details
