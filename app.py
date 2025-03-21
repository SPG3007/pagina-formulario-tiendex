# save this as app.py
from flask import Flask, render_template, request, redirect, url_for, flash
import re

app = Flask(__name__)
app.secret_key = "supersecretkey"

def validar_datos(cedula, nombre, telefono, correo, direccion, tipo):
    if not cedula.isdigit() or len(cedula) > 50:
        return "La cédula/NIT debe ser numérica y tener un máximo de 50 dígitos."
    if not nombre or len(nombre) > 100:
        return "El nombre y apellidos (razón social) son obligatorios y deben tener un máximo de 100 caracteres."
    if not telefono.isdigit() or len(telefono) > 50:
        return "El teléfono debe ser numérico y tener un máximo de 50 dígitos."
    if correo and (len(correo) > 254 or not re.match(r"[^@]+@[^@]+\.[^@]+", correo)):
        return "El correo debe ser válido y tener un máximo de 254 caracteres."
    if direccion and len(direccion) > 180:
        return "La dirección no debe exceder los 180 caracteres."
    return None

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
            return redirect(url_for('formulario'))
    
    return render_template('formulario.html')


if __name__ == "__main__":
    app.run(debug=True)