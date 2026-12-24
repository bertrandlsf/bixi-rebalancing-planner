"""Transforme les erreurs en réponses françaises, sans détail technique."""

import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from messages.french import INVALID_REQUEST, UNEXPECTED_ERROR

logger = logging.getLogger(__name__)


async def answer_invalid_request(_request: Request, error: RequestValidationError) -> JSONResponse:
    invalid_fields = [".".join(map(str, detail["loc"][1:])) for detail in error.errors()]
    return JSONResponse({"message": INVALID_REQUEST, "fields": invalid_fields}, status_code=422)


async def answer_unexpected_error(_request: Request, error: Exception) -> JSONResponse:
    logger.error("Erreur inattendue", exc_info=error)
    return JSONResponse({"message": UNEXPECTED_ERROR}, status_code=500)


def register_error_handlers(service: FastAPI) -> None:
    service.add_exception_handler(RequestValidationError, answer_invalid_request)
    service.add_exception_handler(Exception, answer_unexpected_error)
