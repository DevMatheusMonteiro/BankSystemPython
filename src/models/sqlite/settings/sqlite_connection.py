from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models.interfaces.connection_interface import IDBConnectionHandler, Session, Engine

class SQLiteConnectionHandler(IDBConnectionHandler):
    def __init__(self) -> None:
        self.__connection_string = "sqlite:///storage.db"
        self.__engine = None
        self.__session = None

    @property
    def engine(self) -> Engine | None:
        return self.__engine

    @property
    def session(self) -> Session | None:
        return self.__session

    def connect(self) -> None:
        if self.__engine is None:
            self.__engine = create_engine(self.__connection_string)

    def __enter__(self) -> "SQLiteConnectionHandler":
        session_maker = sessionmaker()
        self.__session = session_maker(bind=self.connect())
        return self

    def __exit__(self, exc_type, exc_value, exc_tb) -> None:
        if self.__session:
            self.__session.close()

sqlite_connection_handler = SQLiteConnectionHandler()
