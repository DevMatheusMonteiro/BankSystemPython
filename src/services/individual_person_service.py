from pydantic import ValidationError
from src.models.entities.individual_person import IndividualPerson
from src.dtos.individual_person_creator_dto import IndividualPersonCreatorDTO
from src.errors.errors_types.http_unprocessable_entity import HttpUnprocessableEntityError
from .interfaces.generic_crud_service_interface import IGenericCrudService

class IndividualPersonService(IGenericCrudService[int, IndividualPerson]):
    def create(self, data: dict) -> IndividualPerson:
        dto = self.__parse_create_input(data)
        individual_person = IndividualPerson(**dto.model_dump())
        self._repository.create(individual_person)
        return individual_person

    def __parse_create_input(self, data: dict) -> IndividualPerson:
        try:
            return IndividualPersonCreatorDTO(**data)
        except ValidationError as e:
            raise HttpUnprocessableEntityError(e.errors()) from e

    def find_by_id(self, entity_id: int) -> IndividualPerson: ...

    def find_all(self) -> list[IndividualPerson]: ...

    def update(self, data: dict) -> None: ...

    def delete(self, entity_id: int) -> None: ...
