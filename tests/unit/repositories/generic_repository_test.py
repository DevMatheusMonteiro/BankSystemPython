from unittest import mock
from sqlalchemy.orm.exc import NoResultFound
import pytest
from src.models.repositories.interfaces.generic_repository_interface import IGenericRepository
from src.errors.errors_types.entity_not_found_error import EntityNotFoundError
from tests.mocks.mock_db_connection import MockDBConnectionHandler

class GenericRepositoryTest:
    repository_class:IGenericRepository
    entity_class:object
    factory: object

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
        entity = self.factory()
        conn = db_connection
        session = conn.session
        repository = self.repository_class(conn)
        repository.create(entity)
        session.add.assert_called_once_with(entity)
        session.commit.assert_called_once()

    def test_find_by_id_found(self, db_connection):
        entity = self.factory(1)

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

        result = repository.find_by_id(1)
        assert result == entity
        session.query.assert_called_once_with(self.entity_class)
        call_args = session.query.return_value.filter.call_args
        expression = call_args.args[0]
        assert expression.left == self.entity_class.id
        assert expression.right.value == 1
        session.query.return_value.filter.return_value.one.assert_called_once()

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
        result = repository.find_by_id(99)

        assert result is None

    def test_find_all(self, db_connection):
        entity_list = [self.factory(1), self.factory(2), self.factory(3)]

        conn = db_connection

        session = conn.session
        (
            session
            .query
            .return_value
            .all
        ).return_value = entity_list

        repository = self.repository_class(conn)

        result = repository.find_all()

        assert len(result) == 3

    def test_update_success(self, db_connection):
        entity = self.factory(1)

        conn = db_connection
        session = conn.session
        (
            session
            .query
            .return_value
            .filter
            .return_value
            .update
        ).return_value = 1

        repository = self.repository_class(conn)
        repository.update(entity)
        session.commit.assert_called_once()

    def test_update_not_found(self, db_connection):
        entity = self.factory(1)

        conn = db_connection
        session = conn.session
        (
            session
            .query
            .return_value
            .filter
            .return_value
            .update
        ).return_value = 0
        repository = self.repository_class(conn)

        with pytest.raises(EntityNotFoundError):
            repository.update(entity)

        session.rollback.assert_called_once()

    def test_delete_success(self, db_connection):
        conn = db_connection
        session = conn.session
        (
            session
            .query
            .return_value
            .filter
            .return_value
            .delete
        ).return_value = 1

        repository = self.repository_class(conn)
        repository.delete(1)
        session.commit.assert_called_once()

    def test_delete_not_found(self, db_connection):
        conn = db_connection
        session = conn.session
        (
            session
            .query
            .return_value
            .filter
            .return_value
            .delete
        ).return_value = 0

        repository = self.repository_class(conn)

        with pytest.raises(EntityNotFoundError):
            repository.delete(1)

        session.rollback.assert_called_once()
