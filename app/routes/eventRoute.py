from app.controllers.eventController import events_get, event_add, updateLikes
from flask import Blueprint

event_bp = Blueprint('events', __name__)

@event_bp.route("/get_events", methods=['GET'])
def get_events():
    return events_get()

@event_bp.route("/add_event", methods=['POST'])
def add_event():
    return event_add()

@event_bp.route("/update_likes", methods=['PUT'])
def update_likes():
    return updateLikes()

def setup_event_routes(app):
    app.register_blueprint(event_bp)