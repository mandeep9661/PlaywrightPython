#Fixture
import pytest
from numba.core.ir import Print


@pytest.fixture(scope="module")   # scope="function"
def prework():
    print("I setup module browser instance")
    return "pass"

@pytest.fixture(scope="function")   # scope="function"
def presecondwork():
    print("I setup module presecondwork instance")
    yield #pause
    print("I teardown module presecondwork instance")

@pytest.mark.smoke
def test_initialise(prework, presecondwork):
    print("this is first test")
    assert prework == "pass"

@pytest.mark.skip
def test_secondcheck(preSetupWork, presecondwork):
    print("this is second test")