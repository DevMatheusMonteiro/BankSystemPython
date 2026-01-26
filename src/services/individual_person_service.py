from pydantic import ValidationError
from src.models.entities.individual_person import IndividualPerson
from src.dtos.individual_person_creator_dto import IndividualPersonCreatorDTO
from src.dtos.individual_person_updater_dto import IndividualPersonUpdaterDTO
from src.errors.errors_types.http_unprocessable_entity import HttpUnprocessableEntityError
from src.errors.errors_types.http_not_found import HttpNotFoundError
from .interfaces.generic_crud_service_interface import IGenericCrudService

class IndividualPersonService(IGenericCrudService[int, IndividualPerson]):
    def create(self, data: dict) -> IndividualPerson:
        dto = self.__parse_create_input(data)
        entity = IndividualPerson(**dto.model_dump())
        self._repository.create(entity)
        return entity

    def __parse_create_input(self, data: dict) -> IndividualPersonCreatorDTO:
        try:
            return IndividualPersonCreatorDTO(**data)
        except ValidationError as e:
            raise HttpUnprocessableEntityError(e.errors()) from e

    def find_by_id(self, entity_id: int) -> IndividualPerson:
        entity = self._repository.find_by_id(entity_id)
        if not entity:
            raise HttpNotFoundError("Individual Person not found.")
        return entity

    def find_all(self) -> list[IndividualPerson]:
        return self._repository.find_all()

    def update(self, data: dict) -> None:
        dto = self.__parse_update_input(data)
        updated_entity = IndividualPerson(**dto.model_dump())
        self._repository.update(updated_entity)

    def __parse_update_input(self, data: dict) -> IndividualPersonUpdaterDTO:
        try:
            return IndividualPersonUpdaterDTO(**data)
        except ValidationError as e:
            raise HttpUnprocessableEntityError(e.errors()) from e

    def delete(self, entity_id: int) -> None:
        self._repository.delete(entity_id)
