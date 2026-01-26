from src.models.entities.individual_person import IndividualPerson


class MockIndividualPersonFactory:
    @staticmethod
    def make_individual_person(entity_id: int = None) -> IndividualPerson:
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

    @staticmethod
    def make_individual_person_valid_json_data(data_id: int = None) -> dict:
        data = {
            "monthly_income":"1000",
            "age":10,
            "full_name":"ACME",
            "mobile_phone":"999999999",
            "email":"acme@corp.com",
            "category":"A",
            "balance":"500",
        }

        data["id"] = data_id

        return data

    @staticmethod
    def make_individual_person_invalid_json_data(data_id: int = None) -> dict:
        data = {
            "monthly_income":None,
            "age":"10",
            "full_name":None,
            "mobile_phone":999999999,
            "email":"acme@corp.com",
            "category":" ",
            "balance":"500",
        }

        data["id"] = data_id

        return data
