from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.database.core import get_db
from app.database.schemas import IncidentCreate, IncidentRead
from app.services.incident_service import IncidentService


router = APIRouter(prefix='/incidents', tags=['incidents'])

@router.post('/create', response_model=IncidentRead, status_code=status.HTTP_201_CREATED)
def create_incident(incident_data: IncidentCreate, db: Session = Depends(get_db)):
    service = IncidentService(db)
    return service.create_incident(incident_data)

@router.get('/{status}', response_model=List[IncidentRead], status_code=status.HTTP_200_OK)
def get_from_status(status: str, db: Session = Depends(get_db)):
    service = IncidentService(db)
    return service.get_from_status(status)

@router.patch('/{incident_id}/status', response_model=IncidentRead, status_code=status.HTTP_200_OK)
def update_status(incident_id: int, new_status: str, db: Session = Depends(get_db)):
    service = IncidentService(db)
    return service.update_status(incident_id, new_status)
