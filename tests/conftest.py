import copy

import pytest
from fastapi.testclient import TestClient

from src.app import app, activities as activities_data


# Snapshot the initial activities so tests can reset state between runs
_INITIAL_ACTIVITIES = copy.deepcopy(activities_data)


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture(autouse=True)
def reset_activities():
    # Restore the in-memory activities dict before each test
    activities_data.clear()
    activities_data.update(copy.deepcopy(_INITIAL_ACTIVITIES))