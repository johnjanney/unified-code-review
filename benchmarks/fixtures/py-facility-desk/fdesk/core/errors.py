# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Error types and handlers that never leak internals."""
import logging

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.responses import JSONResponse

log = logging.getLogger("fdesk.errors")


class NotFound(HTTPException):
    def __init__(self, what: str = "item"):
        super().__init__(status.HTTP_404_NOT_FOUND, f"{what.capitalize()} not found")


class Conflict(HTTPException):
    def __init__(self, message: str):
        super().__init__(status.HTTP_409_CONFLICT, message)


class BadRequest(HTTPException):
    def __init__(self, message: str):
        super().__init__(status.HTTP_400_BAD_REQUEST, message)


def install(app: FastAPI) -> None:
    @app.exception_handler(Exception)
    async def unhandled(request: Request, exc: Exception) -> JSONResponse:
        log.exception("unhandled error on %s %s", request.method, request.url.path)
        return JSONResponse({"detail": "Internal error"}, status_code=500)
