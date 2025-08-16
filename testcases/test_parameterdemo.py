import pytest


@pytest.mark.parametrize("name,role", [("Ram", "QA"), ("Ravi", "Dev")])
def test_validation(name,role):
    assert name!=None
    assert role!=None
@pytest.fixture(scope ="module",params=["www.google.com"])
def val(request):
    return request.param

def test_val(val):
    assert val!=None
