from src.schemas.building import BuildingOut
from src.utils.service import BaseService, transaction_mode


class BuildingService(BaseService):
    _repo = "building"

    @transaction_mode
    async def list_all(self) -> list[BuildingOut]:
        buildings = await self.uow.building.list_all()
        return [BuildingOut.model_validate(b) for b in buildings]
