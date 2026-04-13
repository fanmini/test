from sqlmodel import SQLModel, Field
from sqlalchemy import Column, Text


class ChapterText(SQLModel , table=True):
    id: int | None = Field(default=None, primary_key=True)
    novel_id: int | None = Field(default=None) # 小说id
    chapter_number: int | None = Field(default=None) # 章节编号
    title: str | None = Field(default=None) # 标题
    text: str = Field(default=None, sa_column=Column(Text)) # 正文
    profile: str | None = Field(default=None, sa_column=Column(Text)) # 简介
