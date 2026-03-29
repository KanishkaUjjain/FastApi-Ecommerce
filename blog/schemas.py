from typing import List
from pydantic import BaseModel


class BlogBase(BaseModel):
    title: str
    body: str


class Blog(BlogBase):
    class Config:
        """Enables compatibility with ORM objects by telling Pydantic to read data even if it is not a dict."""
        from_attributes = True


class User(BaseModel):
    name: str
    email: str
    password: str


class ShowUser(BaseModel):
    name: str
    email: str
    blogs: List[Blog] = []
    """Schema for displaying user details."""
    class Config:
        """Enables compatibility with ORM objects by telling Pydantic to read data even if it is not a dict."""
        from_attributes = True


class ShowBlog(BaseModel):
    title: str
    body: str
    creator: ShowUser

    """Schema for displaying blog details."""
    class Config:
        """Enables compatibility with ORM objects by telling Pydantic to read data even if it is not a dict."""
        from_attributes = True


class Login(BaseModel):
    username: str
    password: str

    class Config:
        """Enables compatibility with ORM objects by telling Pydantic to read data even if it is not a dict."""
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: str | None = None
