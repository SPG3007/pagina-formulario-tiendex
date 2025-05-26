from flask import Flask, render_template, request, jsonify, redirect, url_for
from werkzeug.exceptions import NotFound

app = Flask(__name__)

# Datos de ejemplo: configuración de empresas
empresas_config = {
    "1": {
        "acceso": True,
        "insumos": {
            "color_fondo": "#f0f8ff",
            "titulo": "Formulario de Contacto 1"
        }
    },
    "2": {
        "acceso": False,
        "insumos": {}
    },
    "3": {
        "acceso": True,
        "insumos": {
            "color_fondo": "#fff8dc",
            "titulo": "Formulario de Contacto 3"
        }
    }
}


@app.route('/')
def index_root():
    return render_template("404.html"), 404


@app.route('/<empresa_id>')
def formulario_empresa(empresa_id):
    empresa = empresas_config.get(empresa_id)
    if empresa and empresa["acceso"]:
        insumos = empresa["insumos"]
        return render_template("formulario.html", insumos=insumos, empresa_id=empresa_id)
    return render_template("404.html"), 404


@app.route('/enviar', methods=['POST'])
def enviar_datos():
    data = request.get_json()

    campos_obligatorios = ['cedula', 'nombre', 'telefono', 'tipo']
    errores = []

    for campo in campos_obligatorios:
        if not data.get(campo):
            errores.append(f"El campo '{campo}' es obligatorio.")

    if not data['cedula'].isdigit():
        errores.append("La cédula/NIT debe contener solo números.")

    if not data['telefono'].isdigit():
        errores.append("El teléfono debe contener solo números.")

    if errores:
        return jsonify({"success": False, "errores": errores}), 400

    return jsonify({"success": True, "mensaje": "Formulario enviado correctamente"}), 200


@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


if __name__ == '__main__':
    app.run(debug=True)