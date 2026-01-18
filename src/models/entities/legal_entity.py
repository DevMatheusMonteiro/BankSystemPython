from sqlalchemy import Column, Integer, DECIMAL, String
from src.models.sqlite.settings.base import Base

class LegalEntity(Base):
    __tablename__ = "legal_entity"

    id: Column = Column(Integer, primary_key=True, autoincrement=True)
    revenue = Column(DECIMAL, nullable=False)
    age = Column(Integer, nullable=False)
    trade_name = Column(String, nullable=False)
    mobile_phone = Column(String, nullable=False)
    corporate_email = Column(String, nullable=False)
    category = Column(String, nullable=False)
    balance = Column(DECIMAL, nullable=False)

    def __repr__(self):
        return (
            "LegalEntity("
            f"id={self.id}, "
            f"revenue={self.revenue}, "
            f"age={self.age}, "
            f"trade_name={self.trade_name}, "
            f"mobile_phone={self.mobile_phone}, "
            f"corporate_email={self.corporate_email}, "
            f"category={self.category}, "
            f"balance={self.balance})"
        )
