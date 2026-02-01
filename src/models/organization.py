from sqlalchemy import Column, ForeignKey, Integer, String, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.models.base import BaseModel

organization_activities = Table(
    "organization_activities",
    BaseModel.metadata,
    Column("organization_id", ForeignKey("organizations.id"), primary_key=True),
    Column("activity_id", ForeignKey("activities.id"), primary_key=True),
)


class OrganizationModel(BaseModel):
    __tablename__ = "organizations"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    building_id: Mapped[int] = mapped_column(ForeignKey("buildings.id"), nullable=False)

    building: Mapped["BuildingModel"] = relationship(back_populates="organizations")
    phones: Mapped[list["PhoneModel"]] = relationship(back_populates="organization", cascade="all, delete-orphan")
    activities: Mapped[list["ActivityModel"]] = relationship(
        secondary=organization_activities,
        back_populates="organizations",
    )
