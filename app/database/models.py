from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Enum, Integer, Text, DateTime
from datetime import datetime, timezone
import enum
from app.database.core import Base

class Statuses(enum.Enum):
    NEW = 'new'
    IN_PROGRESS = 'in_progress'
    RESOLVED = 'resolved'

class Source(enum.Enum):
    OPERATOR = "operator"
    MONITORING = "monitoring"
    PARTNER = "partner"

class Incident(Base):
    __tablename__ = 'incidents'

    id = Column(Integer, primary_key=True, autoincrement=True)
    description = Column(Text, nullable=False)
    status = Column(Enum(Statuses), nullable=False, default=Statuses.NEW)
    source = Column(Enum(Source), nullable=False)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))