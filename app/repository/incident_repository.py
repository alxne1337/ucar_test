from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import List
from app.database.models import Incident, Statuses
from app.database.schemas import IncidentCreate, IncidentRead

class IncidentRepository():
    def __init__(self, db: Session):
        self.db = db
    
    def get_from_status(self, status: str) -> List[IncidentRead]:
        return self.db.query(Incident).filter(Incident.status == status).all()
    
    def create_incident(self, incident_data: IncidentCreate) -> IncidentRead:
        db_inc = Incident(**incident_data.model_dump())
        self.db.add(db_inc)
        self.db.commit()
        self.db.refresh(db_inc)
        return db_inc
    
    def update_status(self, incident_id: int, new_status: str):
        incident = self.db.query(Incident).filter(Incident.id == incident_id).first()
        if not incident:
            raise HTTPException(status_code=404, detail="Incident not found")

        try:
            incident.status = Statuses(new_status)
        except ValueError:
            raise HTTPException(status_code=400, detail=f"Invalid status '{new_status}'")

        self.db.commit()
        self.db.refresh(incident)
        return incident