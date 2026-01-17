from abc import ABC, abstractmethod
from sqlalchemy import Engine
from sqlalchemy.orm import Session

class IDBConnectionHandler(ABC):
    @property
    @abstractmethod
    def engine(self) -> Engine | None: ...

    @property
    @abstractmethod
    def session(self) -> Session | None: ...

    @abstractmethod
    def connect(self) -> None: ...

    @abstractmethod
    def __enter__(self) -> "IDBConnectionHandler": ...

    @abstractmethod
    def __exit__(self, exc_type, exc_value, exc_tb) -> None: ...
