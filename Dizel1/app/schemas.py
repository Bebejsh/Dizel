from datetime import datetime
from pydantic import BaseModel

# Base schemas
class UserBase(BaseModel):
    username: str

class DieselBase(BaseModel):
    name: str

class PointBase(BaseModel):
    name: str

class EventBase(BaseModel):
    diesel_id: int
    point_id: int
    timestamp: datetime

# Create schemas
class UserCreate(UserBase):
    password: str

class DieselCreate(DieselBase):
    pass

class PointCreate(PointBase):
    pass

class EventCreate(EventBase):
    pass

# Update schemas
class UserUpdate(UserBase):
    password: str

class DieselUpdate(DieselBase):
    pass

class PointUpdate(PointBase):
    pass

class EventUpdate(EventBase):
    pass

# Read schemas
class User(UserBase):
    id: int

    class Config:
        orm_mode = True

class Diesel(DieselBase):
    id: int

    class Config:
        orm_mode = True

class Point(PointBase):
    id: int

    class Config:
        orm_mode = True

class Event(EventBase):
    id: int

    class Config:
        orm_mode = True

# Analysis schema
class Analysis(BaseModel):
    diesel_id: int
    average_time: float
    predicted_arrival: str

    class Config:
        orm_mode = True
