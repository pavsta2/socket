import pytest
from config import LOCALHOST


def pytest_addoption(parser):
    parser.addoption("--host", default=LOCALHOST)
    parser.addoption("--port", default="40404")


@pytest.fixture(scope="session")
def host(request):
    return request.config.getoption("--host")


@pytest.fixture(scope="session")
def port(request):
    return request.config.getoption("--port")