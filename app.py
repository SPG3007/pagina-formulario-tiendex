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
        # Verifica que empresa_id sea un número válido
        empresa_id_int = int(empresa_id)
    except (ValueError, TypeError):
        return render_template('404.html')

    # Validación contra lista de empresas válidas (asumiendo que son enteros)
    data_empresa={}
    data_empresa=tdx.buscarEmpresa(empresa_id,url,tkn)
    codigo_empresa=data_empresa['codigo']
    if codigo_empresa > 0:
        return render_template('formulario.html', empresa_id=empresa_id_int)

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
    
    form,info=tdx.ingresarCliente(data,url,tkn)

    if form:
        return jsonify({'mensaje': 'Datos guardados exitosamente'}), 200
    else:
        return jsonify({'error': info}), 400

def validar_datos(cedula, nombre, telefono, correo, direccion, tipo):
    errores = []
    if not cedula.isdigit() or len(cedula) > 50 or cedula =='' or cedula ==None or cedula== ' ':
        #errores.append("La cédula/NIT debe ser numérica y tener un máximo de 50 dígitos.")
        errores.append("El documento debe de ser válido.")
    
    if not nombre or len(nombre) > 100 or nombre =='' or nombre ==None or nombre== ' ':
        #errores.append("El nombre es obligatorio y debe tener un máximo de 100 caracteres.")
        errores.append("Ingrese un nombre válido.")
    
    if not telefono.isdigit() or len(telefono) > 50 or telefono =='' or telefono ==None or telefono== ' ':
        #errores.append("El teléfono debe ser numérico y tener un máximo de 50 dígitos.")
        errores.append("El teléfono debe ser numérico.")
    
    if correo and (len(correo) > 254 or not re.match(r"[^@]+@[^@]+\.[^@]+", correo)) or correo =='' or correo ==None or correo== ' ':
        #errores.append("El correo debe ser válido y tener un máximo de 254 caracteres.")
        errores.append("El correo debe ser válido.")
    
    if direccion and len(direccion) > 180 or direccion =='' or direccion ==None or direccion== ' ':
        #errores.append("La dirección no debe exceder los 180 caracteres.")
        errores.append("La dirección debe de ser válida.")
    
    if tipo not in ["0", "1"]:
        #errores.append("El tipo de persona debe ser 0 (Natural) o 1 (Jurídica).")
        errores.append("El tipo de persona debe ser Natural o Jurídica.")
    
    return " | ".join(errores) if errores else None

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

if __name__ == "__main__":
    app.run(debug=True)