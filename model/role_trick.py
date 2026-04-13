from sqlmodel import SQLModel, Field

class RoleTrick(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    novel_id: int | None = Field(default=None)  # 小说id
    name: str | None = Field(default=None)      # 姓名
    looks: str | None = Field(default=None)     # 长相
    role_function: str | None = Field(default=None) # 角色功能
    chapters_appear: str | None = Field(default=None) # 出现章节
    other: str | None = Field(default=None)     # 其他信息

    def to_str(self) -> str:
        """返回龙套角色信息的格式化字符串，排除id和novel_id"""
        fields = [
            ('looks', '长相'),
            ('role_function', '角色功能'),
            ('chapters_appear', '出现章节'),
            ('other', '其他信息'),
        ]
        lines = []
        for attr, label in fields:
            value = getattr(self, attr)
            if value is not None:
                lines.append(f"{label}: {value}")
        return "\n".join(lines)
