from sqlmodel import SQLModel, Field
from sqlalchemy import Column, Text


class AdditionalInformation(SQLModel , table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str | None = Field(default=None) # 标题
    text: str = Field(default=None, sa_column=Column(Text)) # 正文
