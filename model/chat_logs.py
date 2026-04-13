import time

from sqlmodel import SQLModel, Field
from sqlalchemy import Column, Text

class ChatLogs(SQLModel , table=True):
    id: int | None = Field(default=None, primary_key=True)
    novel_id: int | None = Field(default=None)  # 小说id
    chat_role: str | None = Field(default=None) # 聊天角色(assistant、user、system)
    chat_text: str | None = Field(default=None, sa_column=Column(Text)) # 聊天内容
    send_time: int | None = Field(default_factory=lambda: int(time.time()))  # 自动填充当前时间戳
