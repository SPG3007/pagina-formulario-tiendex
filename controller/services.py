from flask_mail import Message
from config import mail  

def enviar_correo(destinatario, nombre):
    try:
        mensaje = Message("Confirmación de Registro",
                          sender="tu_correo@gmail.com",
                          recipients=[destinatario])
        mensaje.body = f"Hola {nombre},\n\nTu formulario ha sido recibido con éxito.\n\nGracias por tu registro."

        mail.send(mensaje)
        print("Correo enviado correctamente.")
    except Exception as e:
        print(f"Error al enviar el correo: {str(e)}")