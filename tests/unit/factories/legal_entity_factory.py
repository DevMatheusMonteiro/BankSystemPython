from src.models.entities.legal_entity import LegalEntity


class MockLegalEntityFactory:
    @staticmethod
    def make_legal_entity(entity_id: int = None) -> LegalEntity:
        entity = LegalEntity(
            revenue=1000,
            age=10,
            trade_name="ACME",
            mobile_phone="999999999",
            corporate_email="acme@corp.com",
            category="A",
            balance=500,
        )

        if entity_id:
            entity.id = entity_id

        return entity
