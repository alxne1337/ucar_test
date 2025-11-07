from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime
from .models import Statuses, Source


class IncidentCreate(BaseModel):
    description: str = Field(...)
    status: Statuses = Field(...)
    source: Source = Field(...)


class IncidentRead(BaseModel):
    id: int = Field(...)
    description: str = Field(...)
    status: Statuses = Field(...)
    source: Source = Field(...)
    created_at: datetime = Field(...)

    model_config = ConfigDict(from_attributes=True)
