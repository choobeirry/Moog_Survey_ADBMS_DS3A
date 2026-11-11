from queue import Full

from sqlmodel import Field , SQLModel

class Survey(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    sir: str
    course: str
    year: str
    gender: str
    mandatory: str
    naay_uni: str
    crocs: str
    coffee: str
    adbms: str
