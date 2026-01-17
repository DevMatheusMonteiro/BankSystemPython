import pytest
from sqlalchemy.engine import Engine
from .sqlite_connection import sqlite_connection_handler

pytest.mark.skip(reason="Skipping DB connection test")
def test_connect_to_db():
    assert sqlite_connection_handler.engine is None
    sqlite_connection_handler.connect()
    assert sqlite_connection_handler.engine is not None
    assert isinstance(sqlite_connection_handler.engine, Engine)
