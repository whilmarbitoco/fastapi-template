from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request
import time
import sys


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()

        response = await call_next(request)

        process_time = time.time() - start_time

        log_msg = (
            f"Method: {request.method} - Path: {request.url.path}"
            f" Status Code: {response.status_code} "
            f" Process Time: {process_time:.4f}s"
        )
        print(log_msg, file=sys.stderr, flush=True)

        return response
