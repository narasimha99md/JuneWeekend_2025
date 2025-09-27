## keep all imports & logger code in this file and remove from test_DataExtraction.py file

import pandas as pd
from sqlalchemy import create_engine
import oracledb
import logging
import pytest

from CommonUtils.utils import *
from Configuration.config import *

#### Keep logging code here and remove from test_DataExtraction.py file
logging.basicConfig(
    filename='Logs/logs_extraction.log',
    filemode='a',   # ✅ correct parameter (append mode)
    format='%(asctime)s,%(msecs)d %(name)s %(levelname)s %(message)s',
    level=logging.INFO
    #level=logging.error
)
logger = logging.getLogger(__name__)

######################################################

@pytest.fixture()
def connect_to_oracle_database():
    logger.info(f"Oracle connection is getting established...")
    oracle_engine = create_engine(
        f"oracle+oracledb://{oracle_user}:{oracle_password}@{oracle_host}:{oracle_port}/{service_name}").connect()
    logger.info(f"Oracle connection has been established...")
    yield oracle_engine
    oracle_engine.close()
    logger.info(f"Oracle connection has been closed...")

@pytest.fixture()
def connect_to_mysql_database_staging():
    logger.info(f"MySQL connection is getting established...")
    mysql_engine = create_engine(f"mysql+mysqlconnector://{mysql_user}:{mysql_password}@{mysql_host}:{mysql_port}/{mysql_database}").connect()
    logger.info(f"MySQL connection has been established...")
    yield mysql_engine
    mysql_engine.close()
    logger.info(f"MySQL connection has been closed...")
