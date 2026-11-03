"""Domain errors and the handler that turns them into JSON responses."""

from fastapi import Request, status
from fastapi.responses import JSONResponse


class DomainError(Exception):
    """Base class: the repository raises these, the HTTP layer maps them."""

    status_code = status.HTTP_400_BAD_REQUEST
    code = "domain_error"

    def __init__(self, detail: str) -> None:
        super().__init__(detail)
        self.detail = detail


class ItemNotFoundError(DomainError):
    status_code = status.HTTP_404_NOT_FOUND
    code = "item_not_found"


class DuplicateTitleError(DomainError):
    status_code = status.HTTP_409_CONFLICT
    code = "duplicate_title"


async def domain_error_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, DomainError)
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "code": exc.code},
    )
