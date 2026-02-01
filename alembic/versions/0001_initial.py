from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "buildings",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("address", sa.String(length=255), nullable=False),
        sa.Column("latitude", sa.Float, nullable=False),
        sa.Column("longitude", sa.Float, nullable=False),
    )
    op.create_table(
        "activities",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("parent_id", sa.Integer, sa.ForeignKey("activities.id"), nullable=True),
        sa.Column("depth", sa.Integer, nullable=False),
        sa.CheckConstraint("depth BETWEEN 1 AND 3", name="chk_activity_depth"),
    )
    op.create_table(
        "organizations",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("building_id", sa.Integer, sa.ForeignKey("buildings.id"), nullable=False),
    )
    op.create_index("ix_organizations_name", "organizations", ["name"])
    op.create_table(
        "phones",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("number", sa.String(length=50), nullable=False),
        sa.Column("organization_id", sa.Integer, sa.ForeignKey("organizations.id"), nullable=False),
    )
    op.create_table(
        "organization_activities",
        sa.Column("organization_id", sa.Integer, sa.ForeignKey("organizations.id"), primary_key=True),
        sa.Column("activity_id", sa.Integer, sa.ForeignKey("activities.id"), primary_key=True),
    )

    buildings_table = sa.table(
        "buildings",
        sa.column("id", sa.Integer),
        sa.column("address", sa.String),
        sa.column("latitude", sa.Float),
        sa.column("longitude", sa.Float),
    )
    activities_table = sa.table(
        "activities",
        sa.column("id", sa.Integer),
        sa.column("name", sa.String),
        sa.column("parent_id", sa.Integer),
        sa.column("depth", sa.Integer),
    )
    organizations_table = sa.table(
        "organizations",
        sa.column("id", sa.Integer),
        sa.column("name", sa.String),
        sa.column("building_id", sa.Integer),
    )
    phones_table = sa.table(
        "phones",
        sa.column("id", sa.Integer),
        sa.column("number", sa.String),
        sa.column("organization_id", sa.Integer),
    )
    org_act_table = sa.table(
        "organization_activities",
        sa.column("organization_id", sa.Integer),
        sa.column("activity_id", sa.Integer),
    )

    op.bulk_insert(
        buildings_table,
        [
            {"id": 1, "address": "г. Москва, ул. Ленина 1, офис 3", "latitude": 55.7558, "longitude": 37.6176},
            {"id": 2, "address": "г. Москва, ул. Блюхера 32/1", "latitude": 55.7858, "longitude": 37.6466},
            {"id": 3, "address": "г. Москва, ул. Тверская 10", "latitude": 55.7600, "longitude": 37.6050},
        ],
    )
    op.bulk_insert(
        activities_table,
        [
            {"id": 1, "name": "Еда", "parent_id": None, "depth": 1},
            {"id": 2, "name": "Мясная продукция", "parent_id": 1, "depth": 2},
            {"id": 3, "name": "Молочная продукция", "parent_id": 1, "depth": 2},
            {"id": 4, "name": "Автомобили", "parent_id": None, "depth": 1},
            {"id": 5, "name": "Грузовые", "parent_id": 4, "depth": 2},
            {"id": 6, "name": "Легковые", "parent_id": 4, "depth": 2},
            {"id": 7, "name": "Запчасти", "parent_id": 6, "depth": 3},
            {"id": 8, "name": "Аксессуары", "parent_id": 6, "depth": 3},
        ],
    )
    op.bulk_insert(
        organizations_table,
        [
            {"id": 1, "name": "ООО Рога и Копыта", "building_id": 2},
            {"id": 2, "name": "ИП Молочный Дом", "building_id": 1},
            {"id": 3, "name": "Мясной Двор", "building_id": 1},
            {"id": 4, "name": "АвтоГруз", "building_id": 3},
            {"id": 5, "name": "ЛегкоАвто", "building_id": 3},
            {"id": 6, "name": "АвтоЗапчасть", "building_id": 2},
        ],
    )
    op.bulk_insert(
        phones_table,
        [
            {"id": 1, "number": "2-222-222", "organization_id": 1},
            {"id": 2, "number": "3-333-333", "organization_id": 1},
            {"id": 3, "number": "8-923-666-13-13", "organization_id": 2},
            {"id": 4, "number": "8-800-111-22-33", "organization_id": 3},
            {"id": 5, "number": "8-495-111-11-11", "organization_id": 4},
            {"id": 6, "number": "8-495-222-22-22", "organization_id": 5},
            {"id": 7, "number": "8-495-333-33-33", "organization_id": 6},
        ],
    )
    op.bulk_insert(
        org_act_table,
        [
            {"organization_id": 1, "activity_id": 2},
            {"organization_id": 1, "activity_id": 3},
            {"organization_id": 2, "activity_id": 3},
            {"organization_id": 3, "activity_id": 2},
            {"organization_id": 4, "activity_id": 5},
            {"organization_id": 5, "activity_id": 6},
            {"organization_id": 6, "activity_id": 7},
            {"organization_id": 6, "activity_id": 8},
        ],
    )


def downgrade() -> None:
    op.drop_table("organization_activities")
    op.drop_table("phones")
    op.drop_index("ix_organizations_name", table_name="organizations")
    op.drop_table("organizations")
    op.drop_table("activities")
    op.drop_table("buildings")
