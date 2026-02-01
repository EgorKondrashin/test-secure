from sqlalchemy import CheckConstraint, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.models.base import BaseModel


class ActivityModel(BaseModel):
    __tablename__ = "activities"
    __table_args__ = (CheckConstraint("depth BETWEEN 1 AND 3", name="chk_activity_depth"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("activities.id"), nullable=True)
    depth: Mapped[int] = mapped_column(Integer, nullable=False)

    parent: Mapped["ActivityModel"] = relationship("ActivityModel", remote_side=[id], back_populates="children")
    children: Mapped[list["ActivityModel"]] = relationship("ActivityModel", back_populates="parent")
    organizations: Mapped[list["OrganizationModel"]] = relationship(
        secondary="organization_activities",
        back_populates="activities",
    )
