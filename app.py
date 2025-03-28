from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
app.secret_key = 'supersecreto'

def validar_datos(cedula, nombre, telefono, correo, direccion, tipo):
    errores = []
    
    if not cedula or not cedula.isdigit() or len(cedula) > 50:
        errores.append("La cédula/NIT debe ser numérica y tener un máximo de 50 dígitos.")
    
    if not nombre or len(nombre) > 100:
        errores.append("El nombre es obligatorio y debe tener un máximo de 100 caracteres.")
    
    if not telefono or not telefono.isdigit() or len(telefono) > 50:
        errores.append("El teléfono debe ser numérico y tener un máximo de 50 dígitos.")
    
    if not correo or len(correo) > 254 or not ('@' in correo and '.' in correo):
        errores.append("El correo debe ser válido y tener un máximo de 254 caracteres.")
    
    if not direccion or len(direccion) > 180:
        errores.append("La dirección no debe exceder los 180 caracteres.")
    
    if not tipo.isdigit():
        errores.append("El tipo de persona debe ser un valor numérico.")
    
    return errores

@app.route('/')
def index():
    return render_template('formulario.html')

@app.route('/formulario', methods=['POST'])
def formulario():
    datos = request.get_json()
    
    errores = validar_datos(
        datos.get("cedula", ""), datos.get("nombre", ""), datos.get("telefono", ""), 
        datos.get("correo", ""), datos.get("direccion", ""), datos.get("tipo", "")
    )
    
    if errores:
        return jsonify({"errores": errores}), 400
    
    return jsonify({"mensaje": "Formulario enviado correctamente"}), 200

@app.errorhandler(404)
def pagina_no_encontrada(e):
    return jsonify({"error": "Página no encontrada"}), 404

if __name__ == "__main__":
    app.run(debug=True)
