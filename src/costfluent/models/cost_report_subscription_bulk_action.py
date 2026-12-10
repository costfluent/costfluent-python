from enum import StrEnum


class CostReportSubscriptionBulkAction(StrEnum):
    DELETE = "delete"
    PAUSE = "pause"
    RESUME = "resume"

    def __str__(self) -> str:
        return str(self.value)
