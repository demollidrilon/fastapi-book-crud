from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.middleware.cors import CORSMiddleware
from core.config import settings
from core.logging_config import setup_logging
from core.errors import http_exception_handler, validation_exception_handler, unhandled_exception_handler
from middlewares.logging_middleware import RequestLoggingMiddleware
from db.base import Base
from db.session import engine
from apis.version1.route_books import router as books_router
from fastapi import HTTPException

def include_router(app: FastAPI):
    app.include_router(books_router)

def create_table():
    Base.metadata.create_all(bind = engine)

def start_application() -> FastAPI:
    setup_logging()
    app = FastAPI(title = settings.PROJECT_NAME, version = settings.PROJECT_VERSION)

    app.add_middleware(
        CORSMiddleware,
        allow_origins = ["*"],
        allow_credentials = True,
        allow_methods = ["*"],
        allow_headers = ["*"],
    )

    app.add_middleware(RequestLoggingMiddleware)

    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, unhandled_exception_handler)

    include_router(app)
    create_table()
    return app

app = start_application()