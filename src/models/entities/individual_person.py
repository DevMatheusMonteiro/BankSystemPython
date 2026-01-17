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
