import requests
import pytest
import os

@pytest.fixture(scope="session")
def session():
    with requests.Session() as pok_session:
        pok_session.headers.update({"trainer_token": os.getenv('TOKEN')})
        yield pok_session