from sqlalchemy import Integer, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import JSON as PgJSON
from typing import List, Union
from datetime import datetime

from app.database.database import Base


class PostModel(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str]
    content: Mapped[str]
    category: Mapped[str]
    tags: Mapped[List[str]] = mapped_column(PgJSON, default=list)
    createdAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        default=datetime.now(),
        server_default=func.now(),
    )
    updatedAt: Mapped[Union[datetime, None]] = mapped_column(
        DateTime(timezone=True), 
        onupdate=func.now(),
    )