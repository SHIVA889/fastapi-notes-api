
from datetime import datetime
import uuid
from sqlalchemy import String,text, Boolean, DateTime, ForeignKey, func, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import mapped_column, Mapped, relationship

from app.db.base import Base

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from models.user import User

class Note(Base):
    __tablename__ = "notes"

    id:Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    title:Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    content:Mapped[str]=mapped_column(
        Text,
        nullable=False
    )

    category:Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    is_published:Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        
    )

    created_at:Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    user_id:Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    owner :Mapped["User"] = relationship(
        back_populates="notes"
    )



