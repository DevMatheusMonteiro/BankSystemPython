from src.models.entities.individual_person import IndividualPerson


class MockIndividualPersonFactory:
    @staticmethod
    def make_individual_person(entity_id: int = 1) -> IndividualPerson:
        entity = IndividualPerson(
            monthly_income=1000,
            age=10,
            full_name="ACME",
            mobile_phone="999999999",
            email="acme@corp.com",
            category="A",
            balance=500,
        )

        entity.id = entity_id

        return entity
