# Beispiellösung App CM17 API

from flask import Flask, jsonify, request
import datamodel as dm

db = dm.MyListDB(filename_json="datamodel.json")
# -------------
# API
# -------------
api = Flask(__name__)

# Print-Statments erzeugen Ausgaben, welche im Terminal anzeigen, dass ein Request verarbeitet wird/wurde und weitere Informationen darstellen.


@api.route("/api/entry", methods=["GET", "POST"])
def api_entry():
    db.refresh()  # refresh liest den Inhalt des Files neu
    if request.method == "GET":
        print(" - /entry: GET", len(db))
        return (
            jsonify(list(db)),
            200,
        )  # jsonify erlaubt die Rückgabe von Listen als JSON

    elif request.method == "POST":
        if not request.content_type == "application/json":
            return {"msg": "Bad request, wrong Content-Type"}, 400
        elif not request.json.keys() == {"name", "familyname", "food"}:
            print(" - /entry: POST wrong", dict(request.json))
            return {"msg": "Bad request, wrong keys in content"}, 400
        else:
            db.append(dict(request.json))  # neuen Eintrag in Datenbank einfügen
            db.save_to_file()  # Datenbank speichern
            print(f" - /entry: POST correct {len(db)}", dict(request.json))
            return jsonify(db[-1]), 201
    else:
        return {"msg": "Method not allowed. Only GET and POST allowed."}, 405


@api.route("/api/entry/<int:index>", methods=["GET", "DELETE"])
def api_entry_index(index):
    db.refresh()  # refresh liest den Inhalt des Files neu
    if request.method == "GET":
        print(" - /entry/<int>: GET", index, len(db))
        if index < len(db):
            return jsonify(db[index]), 200
        else:
            return {"msg": f"Entry with index {index} does not exist."}, 404

    elif request.method == "DELETE":
        print(" - /entry/<int>: DELETE", index, len(db))
        if index < len(db):
            db.delete_by_index(index)  # neuen Eintrag in Datenbank einfügen
            db.save_to_file()  # Datenbank speichern
            return {"msg": "Accepted"}, 202
        else:
            return {"msg": f"Entry with index {index} does not exist."}, 404
    else:
        return {"msg": "Method not allowed. Only GET and POST allowed."}, 405


@api.route("/")
def root():
    return "Running: " + __file__


if __name__ == "__main__":
    print("DATA:")
    print(db)
    print("URL MAP:")
    print(api.url_map)
    api.config["JSON_AS_ASCII"] = False
    api.run(host="127.0.0.1", port="5001", debug=True)
