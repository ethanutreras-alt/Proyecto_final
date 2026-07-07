from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/estado", methods=["GET"])
def estado():

    respuesta = {
        "sistema": "Sistema Inteligente de Ventas y Servicios",
        "estado": "Activo",
        "fecha": datetime.now().strftime("%Y-%m-%d"),
        "hora": datetime.now().strftime("%H:%M:%S")
    }

    return jsonify(respuesta)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )