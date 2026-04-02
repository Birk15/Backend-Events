from app.config import get_collection
from flask import request, jsonify

events = get_collection("Events")

def event_add():
    data = request.json
    # Prüfen, ob sowohl 'date' als auch 'image' in den übergebenen Daten enthalten sind
    if 'date' in data and 'image' in data:
        date = data['date']
        year, month, day = date.split('-')
        data['date'] = f"{day}.{month}.{year}"

        highest = events.find_one(sort=[("nr", -1)])  # Dokument mit der höchsten Nummer finden
        if highest and "nr" in highest:
            data['nr'] = highest['nr'] + 1  # Füge die höchste Nummer hinzu
        else:
            data['nr'] = 0  # Standardwert, wenn keine Dokumente vorhanden sind

        # Das Event inkl. Bild in MongoDB speichern
        events.insert_one(data)
        return jsonify({'message': 'Erfolgreich hinzugefügt!'})

    return jsonify({'error': 'Fehlende Daten: Bitte "date" und "image" angeben!'})

def events_get():
    data = list(events.find({}))
    if data:
        for event in data:
            event['_id'] = str(event['_id'])
            # Das Bild kann hier wieder als Base64 im Frontend angezeigt werden
        return jsonify({'message': 'Daten erhalten!', 'data': data})
    return jsonify({'error': 'Keine Daten erhalten'})

def updateLikes():
    try:
        data = request.json  # Erwartet ein JSON-Objekt wie {4: true, 5: false, 2: true}

        print("Erhaltene Date: " + str(data))
        
        for key, value in data.items():  # Iteriere über die JSON-Daten
            result = events.update_one({"nr": int(key)}, {"$inc": {"likes": 1 if value else -1}}, upsert=False)

            if not result:
                return jsonify({"status": "Failure", "message": "No result from update"})
            
            if result.modified_count is None:  # Überprüft, ob modified_count überhaupt eine Zahl ist
                return jsonify({"status": "Failure", "message": "Modified count is None"})
            
            if result.modified_count > 0:
                return jsonify({"status": "Success", "message": "Likes updated"})
        
        return jsonify({"status": "Failure", "message": "No changes made"})
    
    except Exception as e:
        return jsonify({"status": "Error", "message": str(e)})