from sqlmodel import Field, SQLModel, create_engine, Session

from typing import Optional
from dotenv import load_dotenv
import os

load_dotenv(override=True)

engine = create_engine(
    os.environ.get("DATABASE_URL", "sqlite:///./dev-scale_init_test.db")
)


def get_db_session():
    with Session(engine) as session:
        yield session


class Note(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str = Field(default="untitled")
    content: Optional[str] = Field(default="")
