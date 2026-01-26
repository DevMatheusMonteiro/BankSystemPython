from unittest import mock
import pytest
from sqlalchemy.exc import NoResultFound
from src.models.repositories.interfaces.generic_repository_interface import IGenericRepository
from src.services.interfaces.generic_crud_service_interface import IGenericCrudService
from src.errors.errors_types.http_unprocessable_entity import HttpUnprocessableEntityError
from src.errors.errors_types.http_not_found import HttpNotFoundError
from tests.mocks.mock_db_connection import MockDBConnectionHandler

class GenericServiceTest:
    repository_class:IGenericRepository
    service_class: IGenericCrudService
    entity_class:object
    factory_entity:staticmethod
    valid_factory_data:staticmethod
    invalid_factory_data:staticmethod

    @pytest.fixture
    def session_mock(self):
        """
            Factory de sessão mockada
        """
        session = mock.MagicMock()
        return session

    @pytest.fixture
    def db_connection(self, session_mock):
        """
            Factory de conexão mockada compatível com IDBConnectionHandler.
        """
        return MockDBConnectionHandler(session=session_mock)

    def test_create_success(self, db_connection):
        entity = self.valid_factory_data()
        conn = db_connection
        repository = self.repository_class(conn)
        service = self.service_class(repository)
        result = service.create(entity)

        assert isinstance(result, self.entity_class)

    def test_create_fail(self, db_connection):
        entity = self.invalid_factory_data()
        conn = db_connection
        repository = self.repository_class(conn)
        service = self.service_class(repository)

        with pytest.raises(HttpUnprocessableEntityError):
            service.create(entity)

    def test_find_by_id_found(self, db_connection):
        entity = self.factory_entity(1)

        conn = db_connection

        session = conn.session
        (
            session
            .query
            .return_value
            .filter
            .return_value
            .one
        ).return_value = entity

        repository = self.repository_class(conn)
        service = self.service_class(repository)
        result = service.find_by_id(1)
        assert result == entity

    def test_find_by_id_not_found(self, db_connection):
        conn = db_connection

        session = conn.session
        (
            session
            .query
            .return_value
            .filter
            .return_value
            .one
            .side_effect
        ) = NoResultFound()

        repository = self.repository_class(conn)
        service = self.service_class(repository)
        with pytest.raises(HttpNotFoundError):
            service.find_by_id(99)
