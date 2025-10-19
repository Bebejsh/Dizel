from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)

class Diesel(Base):
    __tablename__ = "diesels"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)

class Point(Base):
    __tablename__ = "points"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, index=True)
    diesel_id = Column(Integer, ForeignKey('diesels.id'))
    point_id = Column(Integer, ForeignKey('points.id'))
    timestamp = Column(DateTime)

    diesel = relationship("Diesel")
    point = relationship("Point")
