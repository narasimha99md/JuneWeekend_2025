import pytest


@pytest.mark.prebuilt
def test_TestCase1():
    assert 1==2 ,"TestCase1 Failed"

@pytest.mark.prebuilt
def test_TestCase2():
    assert 1==1 ,"TestCase2 Failed"

@pytest.mark.prebuilt
def test_TestCase3():
    assert 1>2 ,"TestCase3 Failed"

@pytest.mark.prebuilt
def test_TestCase4():
    assert 1 != 2 ,"TestCase4 Failed"