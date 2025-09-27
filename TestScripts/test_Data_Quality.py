### all imports will come from conftest.py

from CommonUtils.utils import *
from Configuration.config import *

### DB details come from conftest.py

### logging code will come from conftest.py

########### Functions to extract

@pytest.mark.smoke
@pytest.mark.regression
def test_DataQuality_supplier_file_availability():
    logger.info(f"Test case File availability check started...")
    try:

        assert check_file_size("TestData/supplier.json"),f"File does not exist in the location"
    except Exception as e:
        logger.error(f"Error while checking file availability ... {e}")
        pytest.fail(f"File not available ... ")
    logger.info(f"Test case File availability check completed...")

#### write functions for other files

### check for referential integrity

