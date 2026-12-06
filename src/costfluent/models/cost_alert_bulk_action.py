from enum import StrEnum


class CostAlertBulkAction(StrEnum):
    ARCHIVE = "archive"
    PAUSE = "pause"
    RESTORE = "restore"
    RESUME = "resume"
    SETCHANNELS = "setChannels"
    SETSEVERITY = "setSeverity"

    def __str__(self) -> str:
        return str(self.value)
