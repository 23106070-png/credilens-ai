import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import backend.app.models  # noqa: F401  (registers all tables)
from backend.app.core.config import settings
from backend.app.database.seed import seed
from backend.app.database.session import Base, get_db
from backend.app.main import app


@pytest.fixture(scope="session")
def test_engine():
    url = settings.test_database_url
    if not url:
        pytest.exit("TEST_DATABASE_URL is not set in .env")
    if url == settings.database_url:
        pytest.exit("TEST_DATABASE_URL must differ from DATABASE_URL")
    engine = create_engine(url)
    yield engine
    engine.dispose()


@pytest.fixture()
def db_session(test_engine):
    """A fresh, seeded test database for every test. Returns a session factory."""
    Base.metadata.drop_all(test_engine)
    Base.metadata.create_all(test_engine)
    factory = sessionmaker(bind=test_engine, autoflush=False, autocommit=False)
    with factory() as db:
        seed(db)
    return factory


@pytest.fixture()
def client(db_session):
    def override_get_db():
        db = db_session()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
