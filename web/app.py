import os
from flask import Flask, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# Leer las 5 variables de entorno
mongo_host = os.environ.get("MONGO_HOST")
mongo_port = os.environ.get("MONGO_PORT")
mongo_user = os.environ.get("MONGO_USER")
mongo_pass = os.environ.get("MONGO_PASS")
mongo_db = os.environ.get("MONGO_DB")


# Armar la URI y conectar
mongo_uri = f"mongodb://{mongo_user}:{mongo_pass}@{mongo_host}:{mongo_port}/?authSource=admin"
client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
db = client[mongo_db]

@app.route("/inicio")
def hola_mundo():
    return "hola mundo"

@app.route("/ping")
def probar_db():
    try:
        client.admin.command("ping")
        return jsonify({"estado": "ok", "base": mongo_db}), 200
    except Exception as e:
        return jsonify({"estado": "error", "detalle": str(e)}), 500