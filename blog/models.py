from .database import Base
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship


class Blog(Base):
    __tablename__ = 'blogs'

    Id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    body = Column(String)

    # Assuming 'users' is the name of the User table
    user_id = Column(Integer, ForeignKey('users.Id'))
    creator = relationship("User", back_populates="blogs")


class User(Base):
    __tablename__ = 'users'

    Id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)
    # In a real application, passwords should be hashed
    password = Column(String)

    blogs = relationship("Blog", back_populates="creator")
