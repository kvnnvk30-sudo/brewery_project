import requests
import pytest



@pytest.fixture
def brewery_client():
    session = requests.Session()
    session.base_url = "https://api.openbrewerydb.org/v1/breweries"
    def get_brewery_data(endpoint: str = "", params: dict = None):
        return session.get(f'{session.base_url}{endpoint}',params=params).json()
    return get_brewery_data




















