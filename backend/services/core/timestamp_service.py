from datetime import datetime, timezone

class TimestampService:
    """
    A service for providing accurate and consistent timestamps.
    """

    def get_current_time(self) -> datetime:
        """
        Returns the current time in UTC with millisecond precision.

        Returns:
            datetime: The current UTC time.
        """
        return datetime.now(timezone.utc)

timestamp_service = TimestampService()
