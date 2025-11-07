from fastapi import HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.repository.incident_repository import IncidentRepository
from app.database.models import Statuses
from app.database.schemas import IncidentCreate, IncidentRead

class IncidentService():
    def __init__(self, db: Session):
        self.repository = IncidentRepository(db)

    def create_incident(self, incident_data: IncidentCreate) -> IncidentRead:
        incident = self.repository.create_incident(incident_data)
        return IncidentRead.model_validate(incident)
    
    def get_from_status(self, status: str) -> List[IncidentRead]:
        incident = self.repository.get_from_status(status)
        return [IncidentRead.model_validate(inc) for inc in incident]
    
    def update_status(self, id: int, new_status: str) -> IncidentRead:
        incident = self.repository.update_status(id, new_status)
        return IncidentRead.model_validate(incident)