from sqlalchemy.orm import Session
from . import schemas, models
from datetime import datetime

# Users
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def create_user(db: Session, user: schemas.UserCreate):
    fake_hashed_password = user.password + "notreallyhashed"
    db_user = models.User(username=user.username, hashed_password=fake_hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user: schemas.UserUpdate):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        db_user.username = user.username
        db_user.hashed_password = user.password + "notreallyhashed"
        db.commit()
        db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
    return db_user

# Diesels
def create_diesel(db: Session, diesel: schemas.DieselCreate):
    db_diesel = models.Diesel(name=diesel.name)
    db.add(db_diesel)
    db.commit()
    db.refresh(db_diesel)
    return db_diesel

def get_diesel(db: Session, diesel_id: int):
    return db.query(models.Diesel).filter(models.Diesel.id == diesel_id).first()

def update_diesel(db: Session, diesel_id: int, diesel: schemas.DieselUpdate):
    db_diesel = db.query(models.Diesel).filter(models.Diesel.id == diesel_id).first()
    if db_diesel:
        db_diesel.name = diesel.name
        db.commit()
        db.refresh(db_diesel)
    return db_diesel

def delete_diesel(db: Session, diesel_id: int):
    db_diesel = db.query(models.Diesel).filter(models.Diesel.id == diesel_id).first()
    if db_diesel:
        db.delete(db_diesel)
        db.commit()
    return db_diesel

# Points
def create_point(db: Session, point: schemas.PointCreate):
    db_point = models.Point(name=point.name)
    db.add(db_point)
    db.commit()
    db.refresh(db_point)
    return db_point

def get_point(db: Session, point_id: int):
    return db.query(models.Point).filter(models.Point.id == point_id).first()

def update_point(db: Session, point_id: int, point: schemas.PointUpdate):
    db_point = db.query(models.Point).filter(models.Point.id == point_id).first()
    if db_point:
        db_point.name = point.name
        db.commit()
        db.refresh(db_point)
    return db_point

def delete_point(db: Session, point_id: int):
    db_point = db.query(models.Point).filter(models.Point.id == point_id).first()
    if db_point:
        db.delete(db_point)
        db.commit()
    return db_point

# Events
def create_event(db: Session, event: schemas.EventCreate):
    db_event = models.Event(
        diesel_id=event.diesel_id,
        point_id=event.point_id,
        timestamp=datetime.utcnow()
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

def get_event(db: Session, event_id: int):
    return db.query(models.Event).filter(models.Event.id == event_id).first()

def update_event(db: Session, event_id: int, event: schemas.EventUpdate):
    db_event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if db_event:
        db_event.diesel_id = event.diesel_id
        db_event.point_id = event.point_id
        db_event.timestamp = event.timestamp
        db.commit()
        db.refresh(db_event)
    return db_event

def delete_event(db: Session, event_id: int):
    db_event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if db_event:
        db.delete(db_event)
        db.commit()
    return db_event

def get_events(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Event).offset(skip).limit(limit).all()
