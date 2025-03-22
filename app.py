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
    # porque estas devolviendo nada (nulo) al metodo, porque si la validacion esta buena o mala no esta dando condicionalidad al metodo
    # la estructura del metodo esta bien, pero le agregaria si el campo existe o no o si esta vacio o no para que no genere error de servidor
    # falta la validacion de tipo de persona si es numerico o no
    # a los condicionales if le falta poner las condiciones verdaderas y las falsas, estas se pueden guardar en una variable y que la variable lo retorne, o tambien hacerlo en un acomulador para que la respuesta le aparezca al usuario en el front y asi lo pueda corregir y volver a mandar

    return None
#mirar cuando se llama una ruta que no este programada (404)
# repasar la estructura de los JSON
# jsonify libreria de flask (python)
# Validación de campos obligatorios cuando me llegan al backend
#https://http.cat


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

    # porque quisite en el mismo formulario utilizar los dos metodos get y post?
    # si bien el metodo flask funciona, aca deberias comenzar a repasar sobre los envios en formatos JSON para que pueda hablar bien el back y el front y queda mas escalable la app


if __name__ == "__main__":
    app.run(debug=True)