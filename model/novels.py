import os

from sqlmodel import SQLModel, Field
from sqlalchemy import Column, Text

class NovelsTest(SQLModel , table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str | None = Field(default=None) # 标题
    info: str | None = Field(default=None, sa_column=Column(Text)) # 小说信息
    world: str | None = Field(default=None, sa_column=Column(Text))  # 世界观
    power_system: str | None = Field(default=None, sa_column=Column(Text)) # 力量体系
    other_settings: str | None = Field(default=None, sa_column=Column(Text)) # 其他设定