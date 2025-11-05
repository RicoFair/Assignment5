from sqlalchemy.orm import Session
from api.models import models, schemas

def create(db: Session, detail: schemas.OrderDetailCreate):
    row = models.OrderDetail(**detail.dict())
    db.add(row); db.commit(); db.refresh(row)
    return row

def read_all(db: Session):
    return db.query(models.OrderDetail).all()

def read_one(db: Session, detail_id: int):
    return db.query(models.OrderDetail).filter(models.OrderDetail.id == detail_id).first()

def update(db: Session, detail_id: int, detail: schemas.OrderDetailUpdate):
    q = db.query(models.OrderDetail).filter(models.OrderDetail.id == detail_id)
    q.update(detail.dict(exclude_unset=True), synchronize_session=False)
    db.commit()
    return q.first()

def delete(db: Session, detail_id: int):
    q = db.query(models.OrderDetail).filter(models.OrderDetail.id == detail_id)
    q.delete(synchronize_session=False)
    db.commit()
