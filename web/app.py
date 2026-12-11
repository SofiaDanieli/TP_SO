import os
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError
from bson.objectid import ObjectId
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
libros_col = db["libros"]
libros_col.create_index("codigo", unique=True)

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

@app.route("/")
def listar_libros():
    libros = list(libros_col.find().sort("titulo", 1))
    return render_template("index.html", libros=libros)


@app.route("/crear", methods=["GET", "POST"])
def crear_libro():
    if request.method == "POST":
        libro = {
            "codigo": request.form.get("codigo", "").strip(),
            "titulo": request.form.get("titulo", "").strip(),
            "autor": request.form.get("autor", "").strip(),
            "anio": request.form.get("anio", "").strip(),
            "genero": request.form.get("genero", "").strip(),
            "resumen": request.form.get("resumen", "").strip(),
        }
        if not libro["codigo"] or not libro["titulo"]:
            return render_template("crear.html", error="Código y Título son obligatorios.", libro=libro)
        if libros_col.find_one({"codigo": libro["codigo"]}):
            return render_template("crear.html", error="Ya existe un libro con ese Código.", libro=libro)
        try:
            libros_col.insert_one(libro)
        except DuplicateKeyError:
            return render_template("crear.html", error="Ya existe un libro con ese Código.", libro=libro)
        return redirect(url_for("listar_libros"))
    return render_template("crear.html", error=None, libro={})


@app.route("/editar/<id>", methods=["GET", "POST"])
def editar_libro(id):
    libro = libros_col.find_one({"_id": ObjectId(id)})
    if not libro:
        return redirect(url_for("listar_libros"))

    if request.method == "POST":
        datos = {
            "codigo": request.form.get("codigo", "").strip(),
            "titulo": request.form.get("titulo", "").strip(),
            "autor": request.form.get("autor", "").strip(),
            "anio": request.form.get("anio", "").strip(),
            "genero": request.form.get("genero", "").strip(),
            "resumen": request.form.get("resumen", "").strip(),
        }
        if not datos["codigo"] or not datos["titulo"]:
            return render_template("editar.html", error="Código y Título son obligatorios.", libro=datos)

        # Verificar que ningún OTRO libro tenga ese mismo código
        if libros_col.find_one({"codigo": datos["codigo"], "_id": {"$ne": ObjectId(id)}}):
            return render_template("editar.html", error="Ya existe otro libro con ese Código.", libro=datos)

        try:
            libros_col.update_one({"_id": ObjectId(id)}, {"$set": datos})
        except DuplicateKeyError:
            return render_template("editar.html", error="Ya existe otro libro con ese Código.", libro=datos)

        return redirect(url_for("listar_libros"))

    return render_template("editar.html", error=None, libro=libro)


@app.route("/eliminar/<id>", methods=["POST"])
def eliminar_libro(id):
    libros_col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("listar_libros"))