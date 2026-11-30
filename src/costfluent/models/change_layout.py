from enum import StrEnum


class ChangeLayout(StrEnum):
    TABLE = "table"
    TREE = "tree"

    def __str__(self) -> str:
        return str(self.value)
