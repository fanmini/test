from sqlmodel import SQLModel, Field
from sqlalchemy import Column, Text

class Role(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    novel_id: int | None = Field(default=None)  # 小说id
    name: str | None = Field(default=None)      # 姓名
    role_type: str | None = Field(default=None) # 角色类型
    age: str | None = Field(default=None)       # 年龄
    gender: str | None = Field(default=None)    # 性别
    looks: str | None = Field(default=None)     # 长相
    character: str | None = Field(default=None, sa_column=Column(Text)) # 性格
    background: str | None = Field(default=None, sa_column=Column(Text)) # 背景
    values: str | None = Field(default=None, sa_column=Column(Text))    # 价值观
    latestStatus: str | None = Field(default=None, sa_column=Column(Text)) # 最新状态
    other: str | None = Field(default=None, sa_column=Column(Text))     # 其他信息
    icon: str | None = Field(default=None)      # 头像

    def to_str(self) -> str:
        """返回角色信息的格式化字符串，排除id和novel_id"""
        fields = [
            ('role_type', '角色类型'),
            ('age', '年龄'),
            ('gender', '性别'),
            ('looks', '长相'),
            ('character', '性格'),
            ('background', '背景'),
            ('values', '价值观'),
            ('latestStatus', '最新状态'),
            ('other', '其他信息'),
            ('icon', '头像'),
        ]
        lines = []
        for attr, label in fields:
            value = getattr(self, attr)
            if value is not None:
                lines.append(f"{label}: {value}")
        return "\n".join(lines)