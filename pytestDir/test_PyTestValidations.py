#Fixtures
import pytest


@pytest.fixture(scope="module")
def preWork():
    print("I setup module instance")
    return "pass"

@pytest.fixture(scope="function")
def secondWork():
    print("I setup secondWork instance")
    yield
    print("tear down validations")


def test_initialCheck(preWork, secondWork):
    print("This is first TestCase")
    assert preWork == "pass"

@pytest.mark.skip
def test_secondCheck(preSetupWork, secondWork):
    print("This is second TestCase")

