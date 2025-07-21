import re
import os
from dotenv import load_dotenv
import servicios as tdx
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify

load_dotenv()

url = os.getenv("URL_TIENDEX")
tkn = os.getenv("KEY_TIENDEX")

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route('/', methods=['GET'])
def inicio():
    return render_template('404.html')

@app.route('/<empresa_id>', methods=['GET', 'POST'])
def formulario_empresa(empresa_id=None):
    try:
        empresa_id_int = int(empresa_id)
    except (ValueError, TypeError):
        return render_template('404.html')

    if not url or not tkn:
        return render_template('404.html')  # Protege si faltan variables de entorno

    data_empresa = tdx.buscarEmpresa(empresa_id, url, tkn)

    if data_empresa.get('codigo', 0) > 0 and data_empresa.get('acceso', True):
        insumos = {
            "titulo": f"Formulario de contacto - Empresa {empresa_id}"
        }
        return render_template('formulario.html', insumos=insumos, empresa_id=empresa_id_int)
    
    return render_template('404.html')

@app.route('/api/guardar', methods=['POST'])
def guardar_datos():
    data = request.json

    if not data:
        return jsonify({'error': 'No se enviaron datos'}), 400

    error = validar_datos(data.get('cedula', ''), data.get('nombre', ''), data.get('telefono', ''),
                          data.get('correo', ''), data.get('direccion', ''), data.get('tipo', ''))

    if error:
        return jsonify({'error': error}), 400

    form, info = tdx.ingresarCliente(data, url, tkn)

    if form:
        return jsonify({'mensaje': 'Datos guardados exitosamente'}), 200
    else:
        return jsonify({'error': info}), 400

def validar_datos(cedula, nombre, telefono, correo, direccion, tipo):
    errores = []
    if not cedula.isdigit() or len(cedula) > 50 or not cedula.strip():
        errores.append("El documento debe de ser válido.")
    if not nombre or len(nombre) > 100 or not nombre.strip():
        errores.append("Ingrese un nombre válido.")
    if not telefono.isdigit() or len(telefono) > 50 or not telefono.strip():
        errores.append("El teléfono debe ser numérico.")
    if correo and (len(correo) > 254 or not re.match(r"[^@]+@[^@]+\.[^@]+", correo)) or not correo.strip():
        errores.append("El correo debe ser válido.")
    if direccion and (len(direccion) > 180 or not direccion.strip()):
        errores.append("La dirección debe de ser válida.")
    if tipo not in ["0", "1"]:
        errores.append("El tipo de persona debe ser Natural o Jurídica.")

    return " | ".join(errores) if errores else None

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

if __name__ == "__main__":
    app.run(debug=True)
