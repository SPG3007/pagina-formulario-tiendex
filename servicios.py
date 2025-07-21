import httpconn as conn

def buscarEmpresa(codigoEmpresa, url, tkn):
    if not url or not tkn:
        return {'codigo': 0}  # Falla si faltan datos críticos

    header = {
        'Content-Type': 'application/json',
        'Authorization': tkn
    }

    body = {'codigoEmpresa': codigoEmpresa}
    url_final = url + 'qr-app/getCompany'

    respuesta, codigo = conn.api_request(url=url_final, method="POST", headers=header, body=body)

    if codigo == 200:
        if not respuesta:
            return {'codigo': 0}
        else:
            # Añadimos flag de acceso (simulación; ajusta según respuesta real del API)
            if respuesta.get('acceso', True):
                respuesta['codigo'] = respuesta.get('codigoEmpresa', 1)
                respuesta['acceso'] = True
            else:
                respuesta['codigo'] = 0
                respuesta['acceso'] = False
            return respuesta
    else:
        return {'codigo': 0, 'acceso': False}


def ingresarCliente(datos, url, tkn):
    header = {
        'Content-Type': 'application/json',
        'Authorization': tkn
    }

    url_final = url + 'qr-app/searchAddCustomer'

    body = {
        'codigoEmpresa': datos.get('codigoEmpresa'),
        'nombre': datos.get('nombre'),
        'telefono': datos.get('telefono'),
        'documentoId': datos.get('cedula'),
        'correo': datos.get('correo'),
        'direccion': datos.get('direccion'),
        'canalVenta': 'QR Tiendex',
        'tipo': int(datos.get('tipo')),
        'ciudad': ' '
    }

    respuesta, codigo = conn.api_request(url=url_final, method="POST", headers=header, body=body)
    data = []

    if codigo == 200:
        return True, data
    else:
        data = respuesta.get('message', 'Error desconocido')
        return False, data
