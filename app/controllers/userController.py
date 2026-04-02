from app.config import get_collection
from flask import jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash
from bson.objectid import ObjectId  # Für die Konvertierung von `user_id` (von String zu MongoDb Datentyp für Ids)

users = get_collection("Users")

# Beispiel für die Hash-Funktion
def hash_password(password):
    return generate_password_hash(password)

from flask import jsonify, request
from werkzeug.security import check_password_hash
from bson.objectid import ObjectId  # Für die Konvertierung von `user_id`

def password_verify():
    try:
        # Daten aus der Anfrage abrufen
        data = request.json
        if not data:
            return jsonify({"error": "Keine Daten gesendet!"}), 400

        plain_password = data.get("plain_password")
        user_id = data.get("user_id")

        if not plain_password or not user_id:
            return jsonify({"error": "Fehlende Daten: plain_password oder user_id"}), 400

        # Benutzer anhand der ID suchen
        current_user = users.find_one({"_id": ObjectId(user_id)})
        if not current_user:
            return jsonify({"error": "Benutzer nicht gefunden"}), 404

        # Gehashtes Passwort abrufen
        hashed_password = current_user.get("password")
        if not hashed_password:
            return jsonify({"error": "Passwort nicht vorhanden"}), 400

        # Passwort überprüfen
        is_valid = check_password_hash(hashed_password, plain_password)
        return jsonify({"valid": is_valid})

    except Exception as e:
        print(f"Error in verify_password: {e}")
        return jsonify({"error": "Ein interner Fehler ist aufgetreten"}), 500


def users_get():
    data = list(users.find({}))
    if data:
        for user in data:
            user['_id'] = str(user['_id'])
            user.pop('password', None)  # Entferne das Passwort aus der Rückgabe
        return jsonify({"message": "Erfolgreich geladen!", "data": data})
    return jsonify({"error": "Fehler beim Laden der User!"})

def getOneUser():
    data = request.args.get("email")
    if data:  # Sicherstellen, dass die E-Mail vorhanden ist
        user = users.find_one({"email": data})  # Korrektes Dictionary
        if user:
            user["_id"] = str(user["_id"])
            return {"status": "success", "data": user}, 200
        else:
            return {"status": "error", "message": "User not found"}, 404
    else:
        return {"status": "error", "message": "Email is required"}, 400


def user_add():
    data = request.json
    if data:
        # Überprüfe, ob `password` vorhanden ist und valide ist
        password = data.get("password")
        if password:
            hashed_password = hash_password(password)
            data["password"] = hashed_password
            data.pop("conPassword", None)  # Entferne das Feld `conPassword`, wenn es vorhanden ist
            users.insert_one(data)
            return jsonify({'message': "User hinzugefügt!"}), 201
        return jsonify({'error': 'Passwort fehlt!'}), 400
    return jsonify({'error': 'Keine Daten gesendet!'}), 400

