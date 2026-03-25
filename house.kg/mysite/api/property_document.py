from fastapi import APIRouter, HTTPException, Depends
from ..database.models import PropertyDocument
from ..database.schema import PropertyDocumentInputSchema, PropertyDocumentOutSchema
from ..database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

property_document_router = APIRouter(prefix='/property_document', tags=['PropertyDocument'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@property_document_router.post('/', response_model=PropertyDocumentOutSchema)
async def create_property_document(property_document: PropertyDocumentInputSchema, db: Session = Depends(get_db)):
    property_document_db = PropertyDocument(**property_document.dict())
    db.add(property_document_db)
    db.commit()
    db.refresh(property_document_db)
    return property_document_db


@property_document_router.get('/', response_model=List[PropertyDocumentOutSchema])
async def list_property_document(db: Session = Depends(get_db)):
    return db.query(PropertyDocument).all()


@property_document_router.get('/{property_document_id}/', response_model=PropertyDocumentOutSchema)
async def detail_property_document(property_document_id: int, db: Session = Depends(get_db)):
    property_document_db = db.query(PropertyDocument).filter(PropertyDocument.id == property_document_id).first()
    if not property_document_db:
        raise HTTPException(detail='write correctly', status_code=400)
    return property_document_db


@property_document_router.put('/{property_document_id}/', response_model=dict)
async def update_property_document(property_document_id: int, property_document: PropertyDocumentInputSchema,
                                   db: Session = Depends(get_db)):
    property_document_db = db.query(PropertyDocument).filter(PropertyDocument.id == property_document_id).first()
    if not property_document_db:
        raise HTTPException(detail='write correctly', status_code=400)

    for key, value in property_document.dict().items():
        setattr(property_document_db, key, value)

    db.commit()
    db.refresh(property_document_db)
    return {'message': 'Документ өзгөртүлдү'}


@property_document_router.delete('/{property_document_id}/', response_model=dict)
async def delete_property_document(property_document_id: int, db: Session = Depends(get_db)):
    property_document_db = db.query(PropertyDocument).filter(PropertyDocument.id == property_document_id).first()
    if not property_document_db:
        raise HTTPException(detail='write correctly', status_code=400)

    db.delete(property_document_db)
    db.commit()
    return {'message': 'Документ өчүрүлдү'}