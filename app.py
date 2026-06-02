from flask import Flask, request, jsonify
import json
import os

# agregamos hotfix rama de git

app = Flask(__name__)

ARCHIVO = "/var/www/html/peritajes.json"

if not os.path.exists(ARCHIVO):
        with open(ARCHIVO, "w") as f:
                json.dump([], f)

def cargar_motos():
        with open(ARCHIVO, "r") as f:
                return json.load(f)

def guardar_motos(motos):
        with open(ARCHIVO, "w") as f:
                json.dump(motos, f, indent=4)

@app.route('/api/peritajes', methods=['GET'])
def obtener_motos():

    x = 1/0

    motos = cargar_motos()
    return jsonify(motos)

@app.route('/api/peritajes', methods=['POST'])
def agregar_moto():

        motos = cargar_motos()
        nueva_moto = request.get_json()

        motos.append(nueva_moto)

        guardar_motos(motos)

        return jsonify({
                "message": "vehiculo recibido exitosamente",
                "moto": nueva_moto
        }), 201

@app.route('/api/peritajes/<placa>', methods=["PUT"])
def actualizar_moto(placa):

        motos = cargar_motos()
        datos = request.get_json()

        for moto in motos:

                if moto["placa"] == placa:

                        moto["modelo"] = datos["modelo"]
                        moto["falla"] = datos["falla"]

                        guardar_motos(motos)

                        return jsonify({
                                "message": "vehiculo actualizado",
                                "moto": moto
                        })

        return jsonify({
                "message": "vehiculo no encontrado"
        }), 404

@app.route('/api/peritajes/<placa>', methods=['DELETE'])
def eliminar_moto(placa):

        motos = cargar_motos()

        for moto in motos:

                if moto["placa"] == placa:

                        motos.remove(moto)

                        guardar_motos(motos)

                        return jsonify({
                                "message": f"vehiculo {placa} entregado al cliente con exito",
                                "moto_removida": moto
                        })

        return jsonify({
                "message": "vehiculo no encontrado"
        }), 404

# NUEVA FUNCION INVENTARIO
@app.route('/api/inventario', methods=['GET'])
def inventario():

        motos = cargar_motos()

        total = len(motos)

        return jsonify({
                "total_motos": total,
                "inventario": motos
        })

if __name__ == "__main__":
        app.run(host="0.0.0.0", port=5000)
