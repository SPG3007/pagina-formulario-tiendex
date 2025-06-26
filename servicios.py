import httpconn as conn


def buscarEmpresa(codigoEmpresa,url,tkn):

    header={ 'Content-Type': 'application/json', 'Authorization':  tkn }
    body={'codigoEmpresa':codigoEmpresa}
    url_final=url+'qr-app/getCompany'

    respuesta=conn.api_request(url=url_final,method="POST",headers=header,body=body)
    
    if respuesta[1]==200:
        if not respuesta[0]:
            return {'codigo':0}
        else:
            return respuesta[0]
    else:
        return {'codigo':0}
    

def ingresarCliente(datos,url,tkn):

    header={ 'Content-Type': 'application/json', 'Authorization':  tkn }
    url_final=url+'qr-app/searchAddCustomer'
    body={
        'codigoEmpresa':datos.get('codigoEmpresa'),
        'nombre':datos.get('nombre'),
        'telefono':datos.get('telefono'),
        'documentoId':datos.get('cedula'),
        'correo':datos.get('correo'),
        'direccion':datos.get('direccion'),
        'canalVenta':'QR Tiendex',
        'tipo':int(datos.get('tipo')),
        'ciudad':' ',
        }
    
    respuesta=conn.api_request(url=url_final,method="POST",headers=header,body=body)
    data=[]
    if respuesta[1]==200:
        #print(respuesta[0])
        return True,data
    else:
        #print(respuesta[0])
        data=respuesta[0]['message']
        return False,data