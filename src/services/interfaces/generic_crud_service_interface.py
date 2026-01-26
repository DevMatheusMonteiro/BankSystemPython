from typing import Generic, TypeVar
from collections.abc import Iterable
from abc import ABC, abstractmethod
from src.models.repositories.interfaces.generic_repository_interface import IGenericRepository

Entity = TypeVar("Entity")
Id = TypeVar("Id")

class IGenericCrudService(ABC, Generic[Id, Entity]):
    """ Interface genérica para services com métodos CRUD padrão """

    def __init__(self, repository: IGenericRepository):
        self._repository = repository

    @abstractmethod
    def create(self, data: dict) -> Entity:
        """
            Cria uma entidade

            Raises:
                HttpBadRequest
                HttpUnprocessableEntity
        """

    @abstractmethod
    def find_by_id(self, entity_id: Id) -> Entity:
        """
            Retorna uma entidade

            Raises:
                HttpNotFound
        """

    @abstractmethod
    def find_all(self) -> Iterable[Entity]:
        """ Retorna uma lista de entidades """

    @abstractmethod
    def update(self, data: dict) -> None:
        """
            Atualiza entidade

            Raises:
                HttpNotFound
        """

    @abstractmethod
    def delete(self, entity_id: Id) -> None:
        """
        Deleta entidade
        
        Raises:
            HttpNotFound
        """
