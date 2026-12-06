"""create table users

Revision ID: 2ef83e335ae2
Revises: 
Create Date: 2026-12-06 13:07:39.028800

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2ef83e335ae2'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'users_table',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('user_id', sa.Uuid, nullable=False),
        sa.Column('email', sa.String(50), unique=True, nullable=False),
        sa.Column('password', sa.String(300), nullable=False),
        sa.Column('role', sa.String(30), nullable=False),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table(
        'users_table'
    )
