import os


def _env_bool(name: str, default: bool = False) -> bool:
    return os.getenv(name, str(default)).strip().lower() in {"1", "true", "yes", "on"}


def _env_int(name: str, default: int) -> int:
    return int(os.getenv(name, default))


class Config:
    ENV = os.getenv("FLASK_ENV", "production")
    DEBUG = _env_bool("FLASK_DEBUG", False)
    TESTING = False

    JSON_SORT_KEYS = False

    MODEL_PATH = os.getenv("MODEL_PATH")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")


class TestConfig(Config):
    MODEL_PATH = "./ML_models/sleep_fatigue_pipeline.skops"
    TESTING = True
    DEBUG = False
