from flask import jsonify

from flask_app.api import api_bp


@api_bp.get("/health")
def health():
    return jsonify(
        {
            "status": "ok"
        }
    )
