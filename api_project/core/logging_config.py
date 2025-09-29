import logging
import logging.config
import os

def setup_logging(level: str = "INFO", log_dir: str = "logs", log_file: str = "app.log") -> None:
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.abspath(os.path.join(log_dir, log_file))

    LOGGING_CONFIG = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "default": {
                "format": "%(asctime)s %(levelname)s %(name)s %(message)s",
            },
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "formatter": "default",
            },
            "file": {
                "class": "logging.handlers.RotatingFileHandler",
                "formatter": "default",
                "filename": log_path,
                "maxBytes": 5_000_000,
                "backupCount": 5,
                "encoding": "utf-8",
                "delay": True,
            },
        },
        "root": {"level": level, "handlers": ["console", "file"]},
        "loggers": {
            "uvicorn.error": {
                "level": "INFO",
                "handlers": ["console", "file"],
                "propagate": False,
            },
            "uvicorn.access": {
                "level": "INFO",
                "handlers": ["console", "file"],
                "propagate": False,
            },
            "app": {
                "level": level,
                "handlers": ["console", "file"],
                "propagate": False,
            },
        },
    }

    logging.config.dictConfig(LOGGING_CONFIG)

    logging.getLogger("app").info("Logging initialized. File at: %s", log_path)