from flask import Flask

def create_app() -> Flask:
    app = Flask(__name__)

    from .main import main
    app.register_blueprint(main)
    return app
