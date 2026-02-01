from src.models import PhoneModel
from src.utils.repository import SqlAlchemyRepository


class PhoneRepository(SqlAlchemyRepository[PhoneModel]):
    _model = PhoneModel
