from decimal import Decimal
from pydantic import BaseModel, StringConstraints, Field
from typing_extensions import Annotated

class IndividualPersonCreatorDTO(BaseModel):
    monthly_income: Annotated[Decimal, Field(gt=Decimal("0"), decimal_places=2)]
    age: int
    full_name: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]
    mobile_phone: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]
    email: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]
    category: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]
    balance: float
