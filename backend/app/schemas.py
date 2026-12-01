from pydantic import BaseModel, Field


class TransactionInput(BaseModel):

    step: int = Field(gt=0)

    type: str

    amount: float = Field(ge=0)

    oldbalanceOrg: float = Field(ge=0)

    oldbalanceDest: float = Field(ge=0)

    hour_of_day: int = Field(ge=0, le=23)

    time_period: str

    hour_sin: float

    hour_cos: float