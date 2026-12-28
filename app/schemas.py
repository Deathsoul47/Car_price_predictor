from pydantic import BaseModel, Field


class UsedCar(BaseModel):
    make: str
    model: str
    year: int = Field(ge=1990)
    km: float = Field(ge=0, lt=1_000_000)
    body_type: str
    fuel_type: str
    transmission: str
    owner_type: str
    city: str


class NewCar(BaseModel):
    make: str
    body_type: str
    fuel_type: str
    displacement: float = Field(gt=0)
    seats: int = Field(ge=1, le=20)
