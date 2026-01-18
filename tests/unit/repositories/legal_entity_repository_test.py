from src.models.repositories.legal_entity_repository import LegalEntityRepository, LegalEntity
from tests.unit.factories.legal_entity_factory import MockLegalEntityFactory
from .generic_repository_test import GenericRepositoryTest

class TestLegalEntityRepository(GenericRepositoryTest):
    repository_class = LegalEntityRepository
    entity_class = LegalEntity
    factory = staticmethod(MockLegalEntityFactory.make_legal_entity)
