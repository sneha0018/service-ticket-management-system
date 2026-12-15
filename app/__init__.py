
import os
from flask import Flask

from config import Config
from app.extensions import db, jwt


def create_app():

    app = Flask(__name__)

    os.makedirs(app.instance_path, exist_ok=True)

    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)

    # Register blueprints
    from app.auth import auth_bp
    from app.tickets import tickets_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(tickets_bp)

    # Import models and create tables
    with app.app_context():
        from app.models import User, Ticket
        db.create_all()

    return app
