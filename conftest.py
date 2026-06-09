import pytest
from pydantic import TypeAdapter


@pytest.fixture
def brewery_data(request, brewery_client):
    test_params = request.param
    raw_data = brewery_client(
        endpoint=test_params.get("endpoint", ""),
        params=test_params.get("params", None)
    )
    expected_type = test_params["expected_type"]
    adapter = TypeAdapter(expected_type)
    return adapter.validate_python(raw_data)