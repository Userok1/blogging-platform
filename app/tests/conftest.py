from fastapi.testclient import TestClient
import pytest
from datetime import datetime
from typing import Any
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import fastapi_app
from app.database.database import Base, get_db
from app.database.models import PostModel


@pytest.fixture()
def client():
    _client = TestClient(fastapi_app)
    return _client


@pytest.fixture
def post_good_data() -> dict[str, Any]:
    data = {
        'title': 'Test title',
        'content': 'Test content',
        'category': 'Test category',
        'tags': ['Python', 'JavaScript'],
    }
    return data


@pytest.fixture
def bad_data():
    data = {
        'title': 'Bad title',
    }
    return data


@pytest.fixture
def put_data_good():
    data = {
        'title': 'Updated data title',
        'content': 'Updated data content',
        'category': 'Updated data category',
        'tags': ['Python', 'Golang'],
    }
    return data


@pytest.fixture
def post_data_returned() -> dict[str, Any]:
    data = {
        'id': 1,
        'title': 'Test title',
        'content': 'Test content',
        'category': 'Test category',
        'tags': ['Python', 'JavaScript'],
        'createdAt': '2025-12-24 21:37:16.382615',
        'updatedAt': None,
    }
    return data


@pytest.fixture
def read_data_add_in_db() -> dict[str, Any]:
    data = {
        'id': 80,
        'title': 'Test title',
        'content': 'Test content',
        'category': 'Test category',
        'tags': ['Python', 'JavaScript'],
        'createdAt': datetime(2025, 12, 24, 21, 37, 16, 382615),
        'updatedAt': None,
    }
    return data


@pytest.fixture
def update_data_returned() -> dict[str, Any]:
    data = {
        'id': 80,
        'title': 'Updated data title',
        'content': 'Updated data content',
        'category': 'Updated data category',
        'tags': ['Python', 'Golang'],
        'createdAt': datetime(2025, 12, 24, 21, 37, 16, 382615),
        'updatedAt': datetime(2026, 13, 25, 22, 38, 17, 382616),
    }
    return data


@pytest.fixture
def mock_engine():
    engine_url = "sqlite:///./test_db.db"
    connect_args = {"check_same_thread": False}
    # Testing engine
    testing_engine = create_engine(engine_url, connect_args=connect_args)

    Base.metadata.create_all(testing_engine)

    yield testing_engine
    
    Base.metadata.drop_all(testing_engine)


@pytest.fixture
def testing_localsession(mock_engine):
    TestingLocalSession = sessionmaker(mock_engine, autoflush=False, expire_on_commit=False)    
    testing_session = TestingLocalSession()

    return testing_session


@pytest.fixture
def setup_testing_db(testing_localsession):
    def get_db_override():
        try:
            yield testing_localsession
        finally:
            testing_localsession.close()

    fastapi_app.dependency_overrides[get_db] = get_db_override
    yield
    fastapi_app.dependency_overrides.clear()
    

@pytest.fixture
def adding_data_in_db(testing_localsession, read_data_add_in_db):
    post_model_data = PostModel(**read_data_add_in_db)
    with testing_localsession.begin():
        testing_localsession.add(post_model_data)
        

@pytest.fixture
def adding_multiple_data_in_db(testing_localsession, read_data_add_in_db):
    post_1 = PostModel(**read_data_add_in_db)
    post_2 = PostModel(**read_data_add_in_db)

    post_2.id = 81
    post_2.tags = ["JavaScript", "Golang"]
    
    with testing_localsession.begin():
        testing_localsession.add(post_1)
        testing_localsession.add(post_2)