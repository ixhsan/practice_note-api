from sqlmodel import SQLModel
from typing import Generic, TypeVar
from pydantic.generics import GenericModel

T = TypeVar("T")


class ResponseModel(GenericModel, Generic[T]):
    message: str
    data: T


class NoteCreate(SQLModel):
    title: str
    content: str


class NoteRead(SQLModel):
    title: str
    content: str
