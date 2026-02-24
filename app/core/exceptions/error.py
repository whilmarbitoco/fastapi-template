from fastapi import status


class HttpError(Exception):
    status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR
    error_code: str = "internal_error"

    def __init__(self, message: str | None = None):
        self.message = message or self.default_message()

    def default_message(self) -> str:
        return "An unexpected error occurred."

    def to_dict(self) -> dict:
        return {
            "success": False,
            "error": {
                "code": self.error_code,
                "message": self.message,
            },
        }