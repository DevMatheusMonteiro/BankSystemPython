from src.models.interfaces.connection_interface import IDBConnectionHandler

class MockDBConnectionHandler(IDBConnectionHandler):
    def __init__(self, session = None):
        self.__session = session

    @property
    def engine(self): ...

    @property
    def session(self):
        return self.__session

    def connect(self) -> None:
        pass

    def __enter__(self) -> "MockDBConnectionHandler":
        return self

    def __exit__(self, exc_type, exc_value, exc_tb) -> None:
        pass
