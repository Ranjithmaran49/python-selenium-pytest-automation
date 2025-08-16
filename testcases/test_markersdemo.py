
import pytest as pytest


@pytest.mark.regression
def test_regression():
    print("test 1")

@pytest.mark.xfail
def test_regression2():   #mentioning that xfile will give you failure method
    print("test 2")
    assert 4==5

@pytest.mark.sanity
def test_regression3():
    print("test 3")

#for executing in terminal pytest -m xfail -v  here -v is verbose it gives extra info abt passed or failure of methods