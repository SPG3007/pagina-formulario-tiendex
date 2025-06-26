document.addEventListener('DOMContentLoaded', function() {
    const form = document.querySelector('form');
    const path = window.location.pathname.split('/');
    const numeroEmpresaFinal = path[path.length - 1];
    let dataLog;

    form.addEventListener('submit', function(event) {
        event.preventDefault();

        const formData = {
            cedula: document.getElementById('cedula').value.trim(),
            nombre: document.getElementById('nombre').value.trim(),
            telefono: document.getElementById('telefono').value.trim(),
            correo: document.getElementById('correo').value.trim(),
            direccion: document.getElementById('direccion').value.trim(),
            tipo: document.getElementById('tipo').value.trim(),
            codigoEmpresa: numeroEmpresaFinal
        };

        fetch('/api/guardar', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {

                    Swal.fire({
                        title: '¡Error!',
                        html: data.error.replace(/\|/g, '<br>'),
                        icon: 'error',
                        confirmButtonText: 'OK'
                    });
                } else {

                    Swal.fire({
                        title: '¡Éxito!',
                        text: 'Formulario enviado correctamente.',
                        icon: 'success',
                        confirmButtonText: 'OK'
                    }).then(() => {
                        form.reset();
                    });
                }
            })
            .catch(() => {
                Swal.fire({
                    title: '¡Error!',
                    text: 'Hubo un problema al enviar el formulario.',
                    icon: 'error',
                    confirmButtonText: 'OK'
                });
            });
    });
});