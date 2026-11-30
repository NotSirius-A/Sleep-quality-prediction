import logging
import sys

from flask_app import create_app

app = create_app()

logging.basicConfig(
    level=app.config["LOG_LEVEL"],
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    stream=sys.stdout,
)

if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])
