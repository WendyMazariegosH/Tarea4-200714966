import os
from flask import Flask, jsonify, request
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")
COLLECTION_NAME = os.getenv("COLLECTION_NAME")
PORT = int(os.getenv("PORT", 5000))

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]


def construir_filtro(args):
    filtro = {}

    rack = args.get("rack")
    fecha_from = args.get("from")
    fecha_to = args.get("to")

    if rack:
        filtro["id_rack"] = rack

    if fecha_from or fecha_to:
        filtro["timestamp"] = {}
        if fecha_from:
            filtro["timestamp"]["$gte"] = fecha_from
        if fecha_to:
            filtro["timestamp"]["$lte"] = fecha_to

    return filtro


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "mensaje": "API de telemetría operativa",
        "endpoints": ["/racks", "/energia", "/temperatura"]
    })


@app.route("/racks", methods=["GET"])
def get_racks():
    try:
        racks = sorted(collection.distinct("id_rack"))
        return jsonify(racks)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/energia", methods=["GET"])
def get_energia():
    try:
        filtro = construir_filtro(request.args)

        cursor = collection.find(
            filtro,
            {"_id": 0, "timestamp": 1, "consumo_energia_kw": 1}
        ).sort("timestamp", 1)

        resultado = list(cursor)
        return jsonify(resultado)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/temperatura", methods=["GET"])
def get_temperatura():
    try:
        filtro = construir_filtro(request.args)

        cursor = collection.find(
            filtro,
            {"_id": 0, "timestamp": 1, "temperatura_rack_c": 1}
        ).sort("timestamp", 1)

        resultado = list(cursor)
        return jsonify(resultado)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=True)