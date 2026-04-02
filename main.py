from app import create_app
from flask_cors import CORS

# Erstelle die Flask-Anwendung
app = create_app()

# Route für die Startseite
@app.route("/")
def home():
    return "Welcome to my Flask App!"

# Ermöglicht Frontend, Daten vom Backend zu laden (CORS aktivieren)
CORS(app)

# Wenn das Skript direkt ausgeführt wird, starte den Server
if __name__ == '__main__':
    app.run(debug=True)  # Starte den Flask-Server im Debug-Modus