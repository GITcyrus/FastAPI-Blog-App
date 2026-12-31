# schemas.py -- defines API input/output

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserBase(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    email: EmailStr = Field(max_length=120)


class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    image_file: str | None
    image_path: str


class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=1, max_length=50)
    email: EmailStr | None = Field(default=None, max_length=120)
    image_file: str | None = Field(default=None, min_length=1, max_length=200)


class PostBase(BaseModel):
    # field validation
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)
    # author: str = Field(min_length=1, max_length=100)


# what we expect for post creation
class PostCreate(PostBase):
    user_id: int


# optional parameters since not all of them will be updated
class PostUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    content: str | None = Field(default=None, min_length=1)


# what we return after a post has been created
class PostResponse(PostBase):
    model_config = ConfigDict(
        from_attributes=True
    )  # can read dictionaries with bracket and 'dot' notation
    # e.g., dict[attr] vs dict.attr

    # id field - typically don't use id since it is a python built-in, but for
    # database models this is common convention, doesn't conflict here
    id: int
    user_id: int
    date_posted: datetime
    author: UserResponse
