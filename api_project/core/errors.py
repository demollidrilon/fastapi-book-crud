import logging
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from schemas.common import ErrorResponse, ErrorDetail

log = logging.getLogger("app.errors")

def _get_trace_id(request: Request) -> str:
    return getattr(request.state, "trace_id", "unknown")

def http_exception_handler(request: Request, exc: HTTPException):
    trace_id = _get_trace_id(request)
    log.warning(f"HTTPException status = {exc.status_code} detail = {exc.detail} traceId = {trace_id}")
    body = ErrorResponse(
        traceId = trace_id,
        error={"code": exc.status_code, "details": [ErrorDetail(message=str(exc.detail)).model_dump()]},
    )
    return JSONResponse(status_code=exc.status_code, content=body.model_dump())

def validation_exception_handler(request: Request, exc: RequestValidationError):
    trace_id = _get_trace_id(request)
    details = []
    for err in exc.errors():
        loc = ".".join(map(str, err.get("loc", [])))
        details.append(ErrorDetail(message = err.get("msg", "Validation error"), field = loc).model_dump())

    log.info(f"ValidationError count = {len(details)} traceId = {trace_id}")
    body = ErrorResponse(
        traceId = trace_id,
        error={"code": 422, "details": details},
    )
    return JSONResponse(status_code = 422, content = body.model_dump())

def unhandled_exception_handler(request: Request, exc: Exception):
    trace_id = _get_trace_id(request)
    log.exception(f"UnhandledException traceId = {trace_id} error = {exc}")
    body = ErrorResponse(
        traceId = trace_id,
        error={"code": 500, "details": [ErrorDetail(message = "Internal server error").model_dump()]},
    )
    return JSONResponse(status_code = 500, content = body.model_dump())