from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from config import app, mail  
from controller.services import enviar_correo
import re

app.secret_key = "supersecretkey"

def validar_datos(cedula, nombre, telefono, correo, direccion, tipo):
    errores = []

    if not cedula.isdigit() or len(cedula) > 50:
        errores.append("La cédula/NIT debe ser numérica y tener un máximo de 50 dígitos.")
    
    if not nombre or len(nombre) > 100:
        errores.append("El nombre es obligatorio y debe tener un máximo de 100 caracteres.")
    
    if not telefono.isdigit() or len(telefono) > 50:
        errores.append("El teléfono debe ser numérico y tener un máximo de 50 dígitos.")
    
    if correo and (len(correo) > 254 or not re.match(r"[^@]+@[^@]+\.[^@]+", correo)):
        errores.append("El correo debe ser válido y tener un máximo de 254 caracteres.")
    
    if direccion and len(direccion) > 180:
        errores.append("La dirección no debe exceder los 180 caracteres.")
    
    if tipo not in ["0", "1"]:
        errores.append("El tipo de persona debe ser 0 (Natural) o 1 (Jurídica).")
    
    return " | ".join(errores) if errores else None

@app.route('/', methods=['GET', 'POST'])
def formulario():
    if request.method == 'POST':
        cedula = request.form['cedula']
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        correo = request.form['correo']
        direccion = request.form['direccion']
        tipo = request.form['tipo']
        
        error = validar_datos(cedula, nombre, telefono, correo, direccion, tipo)
        
        if error:
            flash(error, 'danger')
        else:
            flash("Formulario enviado correctamente", 'success')
            if correo:
                enviar_correo(correo, nombre)  
            return redirect(url_for('formulario'))
    
    return render_template('formulario.html')

@app.route('/api/guardar', methods=['POST'])
def guardar_datos():
    data = request.json

    if not data:
        return jsonify({'error': 'No se enviaron datos'}), 400

    error = validar_datos(data.get('cedula', ''), data.get('nombre', ''), data.get('telefono', ''),
                          data.get('correo', ''), data.get('direccion', ''), data.get('tipo', ''))

    if error:
        return jsonify({'error': error}), 400

    if data.get('correo'):
        enviar_correo(data['correo'], data['nombre'])

    return jsonify({'mensaje': 'Datos guardados exitosamente'}), 200

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

if __name__ == "__main__":
    app.run(debug=True)