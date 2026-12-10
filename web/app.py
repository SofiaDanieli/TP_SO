from flask import Flask


app = Flask(__name__)

@app.route("/inicio")
def hola_mundo():
    return "hola mundo"

    