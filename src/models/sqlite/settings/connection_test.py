from sqlalchemy.engine import Engine
from .connection import db_connection_handler

def test_connect_to_db():
    assert db_connection_handler.engine is None
    db_connection_handler.connect()
    assert db_connection_handler.engine is not None
    assert isinstance(db_connection_handler.engine, Engine)
