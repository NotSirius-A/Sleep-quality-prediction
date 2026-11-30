from flask import Flask

from flask_app.api import api_bp
from flask_app.config import Config


def create_app(config: type[Config] = Config) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config)

    app.register_blueprint(api_bp)

    return app
