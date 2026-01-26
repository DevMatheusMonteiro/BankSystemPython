from src.models.repositories.individual_person_repository import (
    IndividualPerson, IndividualPersonRepository
)
from src.services.individual_person_service import IndividualPersonService
from tests.unit.factories.individual_person_factory import MockIndividualPersonFactory
from .generic_service_test import GenericServiceTest

class TestIndividualPersonService(GenericServiceTest):
    repository_class = IndividualPersonRepository
    service_class = IndividualPersonService
    entity_class = IndividualPerson
    factory_entity = staticmethod(MockIndividualPersonFactory.make_individual_person)
    valid_factory_data = staticmethod(MockIndividualPersonFactory
                                      .make_individual_person_valid_json_data)
    invalid_factory_data = staticmethod(MockIndividualPersonFactory
                                   .make_individual_person_invalid_json_data)
