from enum import StrEnum


class SegmentSplitMethodValue(StrEnum):
    EVEN = "even"
    METRIC = "metric"
    PERCENT = "percent"
    PROPORTIONAL = "proportional"

    def __str__(self) -> str:
        return str(self.value)
