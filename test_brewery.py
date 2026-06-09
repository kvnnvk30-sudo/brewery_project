import pytest
from typing import List
from models import BreweryResponse
pytest_plugins = ["client"]


@pytest.mark.parametrize(
    'brewery_data',
    [{
        'endpoint': '/5128df48-79fc-4f0f-8b52-d06be54d0cec',
        'expected_type': BreweryResponse
    }],
indirect=True
)
def test_validate_brewery(brewery_data):
    assert brewery_data.name == "(405) Brewing Co"
    assert brewery_data.country == "United States"


@pytest.mark.parametrize(
    'brewery_data',
    [{
        'endpoint': '/search',
        'params': {"query": "dog"},
        'expected_type': List[BreweryResponse]
    }],
    indirect=True
)
def test_search_brewery(brewery_data):
    assert len(brewery_data)>0
    for brewery in brewery_data:
        assert brewery.name


@pytest.mark.parametrize(
    "brewery_data",
    [{
        "params": {"by_type": "micro", "per_page": 3},
        "expected_type": List[BreweryResponse]
    }],
    indirect=True
)
def test_filter_brewery_by_type(brewery_data):
    assert len(brewery_data) == 3
    for brewery in brewery_data:
        assert brewery.brewery_type == "micro"
