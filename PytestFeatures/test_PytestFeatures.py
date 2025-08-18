import pytest

@pytest.mark.order(4)
@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.skip(reason="Work in progress")
def test_TestCase1():
    assert 1==2 ,"TestCase1 Failed"

@pytest.mark.order(3)
@pytest.mark.smoke
def test_TestCase2():
    assert 1==1 ,"TestCase2 Failed"

@pytest.mark.order(2)
@pytest.mark.regression
@pytest.mark.xfail
def test_TestCase3():
    assert 1>2 ,"TestCase3 Failed"

@pytest.mark.order(1)
@pytest.mark.regression
def test_TestCase4():
    assert 1 != 2 ,"TestCase4 Failed"