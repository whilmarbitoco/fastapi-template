from fastapi import status
from .error import HttpError



class BadRequest(HttpError):
    status_code = status.HTTP_400_BAD_REQUEST
    error_code = "bad_request"

    def default_message(self):
        return "Bad request."


class Unauthorized(HttpError):
    status_code = status.HTTP_401_UNAUTHORIZED
    error_code = "unauthorized"

    def default_message(self):
        return "Authentication required."


class Forbidden(HttpError):
    status_code = status.HTTP_403_FORBIDDEN
    error_code = "forbidden"

    def default_message(self):
        return "Access denied."


class NotFound(HttpError):
    status_code = status.HTTP_404_NOT_FOUND
    error_code = "not_found"

    def default_message(self):
        return "Resource not found."


class Conflict(HttpError):
    status_code = status.HTTP_409_CONFLICT
    error_code = "conflict"

    def default_message(self):
        return "Resource conflict."


class UnprocessableEntity(HttpError):
    status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
    error_code = "unprocessable_entity"

    def default_message(self):
        return "Validation failed."
    

class InternalServerError(HttpError):
    status_code = 500
    error_code = "internal_server_error"

    def default_message(self):
        return "Internal server error."


class ServiceUnavailable(HttpError):
    status_code = 503
    error_code = "service_unavailable"

    def default_message(self):
        return "Service temporarily unavailable."