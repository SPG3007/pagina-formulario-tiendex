import requests

def api_request(url, method="GET", headers=None, body=None, params=None):
    respuesta = {}
    codigo_respuesta = 0

    try:
        method = method.upper()
        if method == "GET":
            response = requests.get(url, headers=headers, params=params)
        elif method == "POST":
            response = requests.post(url, headers=headers, json=body, params=params)
        else:
            raise ValueError("Método HTTP no soportado: solo se permite GET o POST")

        codigo_respuesta = response.status_code

        if response.content and 'application/json' in response.headers.get('Content-Type', ''):
            try:
                respuesta = response.json()
            except ValueError:
                respuesta = {"error": "No se pudo decodificar el JSON", "text": response.text}
        else:
            if codigo_respuesta == 200:
                respuesta = {"message": "Transacción realizada con éxito", "status_code": codigo_respuesta}
            else:
                respuesta = {"message": "Verifica la petición", "status_code": codigo_respuesta}

        return respuesta, codigo_respuesta

    except requests.exceptions.RequestException as e:
        return {"error": "Fallo de conexión o timeout", "detalle": str(e)}, 503
