from sqlalchemy.orm.exc import NoResultFound
from src.models.entities.individual_person import IndividualPerson
from src.models.repositories.interfaces.generic_repository_interface import IGenericRepository
from src.models.interfaces.connection_interface import IDBConnectionHandler
from src.errors.errors_types.entity_not_found_error import EntityNotFoundError

class IndividualPersonRepository(IGenericRepository[int, IndividualPerson]):
    def __init__(self, db_connection: IDBConnectionHandler) -> None:
        self.__db_connection = db_connection

    def create(self, entity: IndividualPerson) -> None:
        with self.__db_connection as db:
            try:
                db.session.add(entity)
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                raise e

    def find_by_id(self, entity_id: int) -> IndividualPerson | None:
        with self.__db_connection as db:
            try:
                entity = (
                    db.session
                    .query(IndividualPerson)
                    .filter(IndividualPerson.id == entity_id)
                    .one()
                )
                return entity
            except NoResultFound:
                return None

    def find_all(self) -> list[IndividualPerson]:
        with self.__db_connection as db:
            try:
                entities = db.session.query(IndividualPerson).all()
                return entities
            except NoResultFound:
                return []

    def update(self, entity: IndividualPerson) -> None:
        with self.__db_connection as db:
            try:
                rows = (
                    db.session
                    .query(IndividualPerson)
                    .filter(IndividualPerson.id == entity.id)
                    .update(
                        {
                            "monthly_income": entity.monthly_income,
                            "age": entity.age,
                            "full_name": entity.full_name,
                            "mobile_phone": entity.mobile_phone,
                            "email": entity.email,
                            "category": entity.category,
                            "balance": entity.balance
                        }
                    )
                )

                if rows == 0:
                    raise EntityNotFoundError("Individual Person not found.")

                db.session.commit()
            except Exception as e:
                db.session.rollback()
                raise e

    def delete(self, entity_id: int) -> None:
        with self.__db_connection as db:
            try:
                rows = (db.session
                        .query(IndividualPerson)
                        .filter(IndividualPerson.id == entity_id)
                        .delete()
                    )
                if rows == 0:
                    raise EntityNotFoundError("Legal entity not found.")

                db.session.commit()
            except Exception as e:
                db.session.rollback()
                raise e
