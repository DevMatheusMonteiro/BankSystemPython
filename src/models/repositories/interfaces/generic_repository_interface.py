from typing import Generic, TypeVar
from collections.abc import Iterable
from abc import ABC, abstractmethod

ID = TypeVar("ID")
Entity = TypeVar("Entity")

class IGenericRepository(ABC, Generic[ID, Entity]):
    """ Interface genérica para repositórios com métodos CRUD padrão """
    @abstractmethod
    def create(self, entity: Entity) -> None: ...

    @abstractmethod
    def find_by_id(self, entity_id: ID) -> Entity | None: ...

    @abstractmethod
    def find_all(self) -> Iterable[Entity]: ...

    @abstractmethod
    def update(self, entity: Entity) -> None: ...

    @abstractmethod
    def delete(self, entity_id: ID) -> None: ...
