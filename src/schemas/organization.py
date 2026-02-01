from pydantic import BaseModel, ConfigDict

from src.schemas.activity import ActivityOut
from src.schemas.building import BuildingOut


class OrganizationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    building: BuildingOut
    phones: list[str]
    activities: list[ActivityOut]
