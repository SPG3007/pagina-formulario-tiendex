import requests

def api_request(url, method="GET", headers=None, body=None, params=None):
    respuesta = {}
    codigo_respuesta = 0

    try:
        # Ejecutar la petición HTTP
        method = method.upper()
        if method == "GET":
            response = requests.get(url, headers=headers, params=params)
        elif method == "POST":
            response = requests.post(url, headers=headers, json=body, params=params)
        else:
            raise ValueError("Método HTTP no soportado: solo se permite GET o POST")

        codigo_respuesta = response.status_code
        #print(f"Status Code: {codigo_respuesta}")

        # Manejo de cuerpo vacío o sin JSON
        if response.content and 'application/json' in response.headers.get('Content-Type', ''):
            try:
                respuesta = response.json()
            except ValueError:
                respuesta = {"error": "No se pudo decodificar el JSON", "text": response.text}
        else:
            if codigo_respuesta==200:
                respuesta = {"message": "Transacción realizada con éxito", "status_code": codigo_respuesta}
            else:
                respuesta = {"message": "Verifica la petición", "status_code": codigo_respuesta}

        # Clasificación del código de estado quitar los print antes de ir a prod
        if codigo_respuesta == 200:
            pass  # OK
        elif codigo_respuesta == 204:
            pass#print("Sin contenido (204)")
        elif codigo_respuesta == 400:
            pass#print("Error 400: Solicitud incorrecta")
        elif codigo_respuesta == 401:
            pass#print("Error 401: No autorizado")
        elif codigo_respuesta == 403:
            pass#print("Error 403: Prohibido")
        elif codigo_respuesta == 404:
            pass#print("Error 404: No encontrado")
        elif codigo_respuesta == 550:
            pass#print("Error 550: Personalizado")
        elif 500 <= codigo_respuesta < 600:
            pass#print(f"Error del servidor: {codigo_respuesta}")
        else:
            pass#print(f"Respuesta con código no manejado explícitamente: {codigo_respuesta}")

        return respuesta, codigo_respuesta

    except requests.exceptions.RequestException as e:
        pass#print(f"Error de conexión o excepción de red: {e}")
        return {"error": "Fallo de conexión o timeout", "detalle": str(e)}, 503
