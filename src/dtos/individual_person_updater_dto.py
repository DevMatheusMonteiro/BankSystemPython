from decimal import Decimal
from pydantic import BaseModel, StringConstraints, Field
from typing_extensions import Annotated

class IndividualPersonUpdaterDTO(BaseModel):
    monthly_income: Annotated[Decimal, Field(gt=Decimal("0"), decimal_places=2)] = None
    age: int = None
    full_name: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)] = None
    mobile_phone: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)] = None
    email: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)] = None
    category: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)] = None
    balance: float = None
