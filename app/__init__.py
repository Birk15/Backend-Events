from flask import Flask
from app.config import Config
from app.routes.userRoute import setup_user_routes
from app.routes.eventRoute import setup_event_routes

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    setup_user_routes(app)
    setup_event_routes(app)

    return app