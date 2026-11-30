from flask import Blueprint

api_bp = Blueprint("api", __name__, url_prefix="/api")

from flask_app.api import health, inference
