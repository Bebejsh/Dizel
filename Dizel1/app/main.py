from fastapi import FastAPI, Depends, HTTPException, APIRouter, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from jose import jwt
from datetime import datetime, timedelta
from app.auth import verify_token
from app import models, schemas, crud, database, dependencies, rabbitmq
from app.database import Base, engine
from fastapi.staticfiles import StaticFiles
import json

Base.metadata.create_all(bind=engine)
SECRET_KEY = "-"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

app = FastAPI()

QUEUE_NAME = "diesel_movement"
rabbitmq_client = rabbitmq.RabbitMQClient(queue_name=QUEUE_NAME)
@app.get("/users/{user_id}", response_model=schemas.User)
def get_user(user_id: int, db: Session = Depends(dependencies.get_db)):
    db_user = crud.get_user(db=db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(dependencies.get_db)):
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    return crud.create_user(db=db, user=user)

@app.put("/users/{user_id}", response_model=schemas.User)
def update_user(user_id: int, user: schemas.UserUpdate, db: Session = Depends(dependencies.get_db)):
    db_user = crud.get_user(db=db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return crud.update_user(db=db, user_id=user_id, user=user)

@app.delete("/users/{user_id}", response_model=schemas.User)
def delete_user(user_id: int, db: Session = Depends(dependencies.get_db)):
    db_user = crud.get_user(db=db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return crud.delete_user(db=db, user_id=user_id)

@app.post("/diesels/", response_model=schemas.Diesel)
def create_diesel(diesel: schemas.DieselCreate, db: Session = Depends(dependencies.get_db)):
    return crud.create_diesel(db=db, diesel=diesel)

@app.get("/diesels/{diesel_id}", response_model=schemas.Diesel)
def get_diesel(diesel_id: int, db: Session = Depends(dependencies.get_db)):
    db_diesel = crud.get_diesel(db=db, diesel_id=diesel_id)
    if not db_diesel:
        raise HTTPException(status_code=404, detail="Diesel not found")
    return db_diesel

@app.put("/diesels/{diesel_id}", response_model=schemas.Diesel)
def update_diesel(diesel_id: int, diesel: schemas.DieselUpdate, db: Session = Depends(dependencies.get_db)):
    db_diesel = crud.get_diesel(db=db, diesel_id=diesel_id)
    if not db_diesel:
        raise HTTPException(status_code=404, detail="Diesel not found")
    return crud.update_diesel(db=db, diesel_id=diesel_id, diesel=diesel)

@app.delete("/diesels/{diesel_id}", response_model=schemas.Diesel)
def delete_diesel(diesel_id: int, db: Session = Depends(dependencies.get_db)):
    db_diesel = crud.get_diesel(db=db, diesel_id=diesel_id)
    if not db_diesel:
        raise HTTPException(status_code=404, detail="Diesel not found")
    return crud.delete_diesel(db=db, diesel_id=diesel_id)

@app.post("/points/", response_model=schemas.Point)
def create_point(point: schemas.PointCreate, db: Session = Depends(dependencies.get_db)):
    return crud.create_point(db=db, point=point)

@app.get("/points/{point_id}", response_model=schemas.Point)
def get_point(point_id: int, db: Session = Depends(dependencies.get_db)):
    db_point = crud.get_point(db=db, point_id=point_id)
    if not db_point:
        raise HTTPException(status_code=404, detail="Point not found")
    return db_point

@app.put("/points/{point_id}", response_model=schemas.Point)
def update_point(point_id: int, point: schemas.PointUpdate, db: Session = Depends(dependencies.get_db)):
    db_point = crud.get_point(db=db, point_id=point_id)
    if not db_point:
        raise HTTPException(status_code=404, detail="Point not found")
    return crud.update_point(db=db, point_id=point_id, point=point)

@app.delete("/points/{point_id}", response_model=schemas.Point)
def delete_point(point_id: int, db: Session = Depends(dependencies.get_db)):
    db_point = crud.get_point(db=db, point_id=point_id)
    if not db_point:
        raise HTTPException(status_code=404, detail="Point not found")
    return crud.delete_point(db=db, point_id=point_id)

@app.post("/events/", response_model=schemas.Event)
def create_event(event: schemas.EventCreate, db: Session = Depends(dependencies.get_db)):
    db_event = crud.create_event(db=db, event=event)
    message = json.dumps(event.dict())
    rabbitmq_client.publish(message)
    return db_event

@app.get("/events/{event_id}", response_model=schemas.Event)
def get_event(event_id: int, db: Session = Depends(dependencies.get_db)):
    db_event = crud.get_event(db=db, event_id=event_id)
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    return db_event

@app.put("/events/{event_id}", response_model=schemas.Event)
def update_event(event_id: int, event: schemas.EventUpdate, db: Session = Depends(dependencies.get_db)):
    db_event = crud.get_event(db=db, event_id=event_id)
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    return crud.update_event(db=db, event_id=event_id, event=event)

@app.delete("/events/{event_id}", response_model=schemas.Event)
def delete_event(event_id: int, db: Session = Depends(dependencies.get_db)):
    db_event = crud.get_event(db=db, event_id=event_id)
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    return crud.delete_event(db=db, event_id=event_id)

@app.get("/events/", response_model=list[schemas.Event])
def read_events(skip: int = 0, limit: int = 10, db: Session = Depends(dependencies.get_db)):
    events = crud.get_events(db, skip=skip, limit=limit)
    return events

@app.get("/analyses/", response_model=list[schemas.Analysis])
def read_analyses(skip: int = 0, limit: int = 10, db: Session = Depends(dependencies.get_db)):
    analyses = db.query(models.Analysis).offset(skip).limit(limit).all()
    return analyses

@app.get("/secure-endpoint/")
def secure_endpoint(token: str = Depends(verify_token)):
    return {"message": "Secure endpoint"}

def authenticate_user(db: Session, username: str, password: str):
    user = crud.get_user_by_username(db, username=username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

@app.post("/token")
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(dependencies.get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = jwt.encode(
        {"sub": user.username, "exp": datetime.utcnow() + access_token_expires},
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return {"access_token": access_token, "token_type": "bearer"}

app.mount("/", StaticFiles(directory="static", html=True), name="static")
