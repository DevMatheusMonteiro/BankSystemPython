from typing import Generic, TypeVar
from abc import ABC, abstractmethod

ID = TypeVar("ID")

class IGenericCrudController(ABC, Generic[ID]):
    """ Interface genérica para controllers com métodos CRUD padrão """
    @abstractmethod
    def create(self, data: dict) -> dict:
        """
            Cria uma entidade
            Raises:
                HttpBadRequest
        """

    @abstractmethod
    def find_by_id(self, entity_id: ID) -> dict:
        """
            Retorna dicionário com uma entidade
            Raises:
                HttpNotFound
        """

    @abstractmethod
    def find_all(self) -> dict:
        """ Retorna um dicionário com uma lista de entidades """

    @abstractmethod
    def update(self, data: dict) -> dict:
        """
            Atualiza entidade
            Raises:
                HttpNotFound
        """

    @abstractmethod
    def delete(self, entity_id: ID) -> None:
        """
        Deleta entidade
        
        Raises:
            EntityNotFound
        """
