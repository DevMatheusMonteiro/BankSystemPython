from sqlalchemy import Column, Integer, DECIMAL, String
from src.models.sqlite.settings.base import Base

class IndividualPerson(Base):
    __tablename__ = "individual_person"

    id: Column = Column(Integer, primary_key=True, autoincrement=True)
    monthly_income = Column(DECIMAL, nullable=False)
    age = Column(Integer, nullable=False)
    full_name = Column(String, nullable=False)
    mobile_phone = Column(String, nullable=False)
    email = Column(String, nullable=False)
    category = Column(String, nullable=False)
    balance = Column(DECIMAL, nullable=False)

    def __repr__(self):
        return (
            "IndividualPerson("
            f"id={self.id}, "
            f"monthly_income={self.monthly_income}, "
            f"age={self.age}, "
            f"full_name={self.full_name}, "
            f"mobile_phone={self.mobile_phone}, "
            f"email={self.email}, "
            f"category={self.category}, "
            f"balance={self.balance})"
        )
