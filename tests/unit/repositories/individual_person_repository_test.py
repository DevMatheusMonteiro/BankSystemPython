from src.models.repositories.individual_person_repository import (
    IndividualPerson, IndividualPersonRepository
)
from tests.unit.factories.individual_person_factory import MockIndividualPersonFactory
from .generic_repository_test import GenericRepositoryTest

class TestIndividualPersonRepository(GenericRepositoryTest):
    repository_class = IndividualPersonRepository
    entity_class = IndividualPerson
    factory = staticmethod(MockIndividualPersonFactory.make_individual_person)
