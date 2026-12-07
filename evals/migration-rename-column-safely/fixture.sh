#!/usr/bin/env bash
# Builds the fixture project for the `migration-rename-column-safely` case in the empty workspace.
set -euo pipefail

mkdir -p "$(dirname README.md)"
cat > README.md <<'__FIXTURE_EOF__'
# accounts

SQLAlchemy models, Alembic migrations in `migrations/versions`. Deploys are rolling: two versions run at once.

__FIXTURE_EOF__
mkdir -p "$(dirname app/models.py)"
cat > app/models.py <<'__FIXTURE_EOF__'
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    fullname: Mapped[str] = mapped_column()

__FIXTURE_EOF__
mkdir -p "$(dirname migrations/versions/0001_users.py)"
cat > migrations/versions/0001_users.py <<'__FIXTURE_EOF__'
revision = "0001"
down_revision = None

import sqlalchemy as sa
from alembic import op


def upgrade():
    op.create_table("users", sa.Column("id", sa.Integer, primary_key=True), sa.Column("fullname", sa.String, nullable=False))


def downgrade():
    op.drop_table("users")

__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
