from sqlmodel import SQLModel, Field
from sqlalchemy import Column, Text

class PromptTemplate(SQLModel , table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str | None = Field(default=None) # 模板名称
    content: str | None = Field(default=None, sa_column=Column(Text))
    order_num:int | None = Field(default=None)  # 排序编号
