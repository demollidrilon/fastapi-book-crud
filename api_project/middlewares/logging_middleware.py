import logging
import time
import uuid
from typing import Callable

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger("app.request")

CORRELATION_HEADER = "X-Request-ID"

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: Callable):
        trace_id = request.headers.get(CORRELATION_HEADER, str(uuid.uuid4()))
        request.state.trace_id = trace_id

        start = time.time()
        path = request.url.path
        method = request.method
        client = request.client.host if request.client else "unknown"

        logger.info(f"IN {method} {path} traceId={trace_id} client={client}")

        try:
            response = await call_next(request)
        except Exception as ex:
            duration_ms = int((time.time() - start) * 1000)
            logger.exception(f"EX {method} {path} traceId = {trace_id} durationMs = {duration_ms} error = {ex}")
            raise

        duration_ms = int((time.time() - start) * 1000)
        logger.info(
            f"OUT {method} {path} status = {response.status_code} traceId = {trace_id} durationMs = {duration_ms}"
        )

        response.headers[CORRELATION_HEADER] = trace_id
        return response