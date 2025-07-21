document.addEventListener('DOMContentLoaded', function () {
    const form = document.querySelector('form');
    const path = window.location.pathname.split('/');
    const numeroEmpresaFinal = path[path.length - 1];

    form.addEventListener('submit', function (event) {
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
        .then(response => response.json()
            .then(data => ({ status: response.status, body: data }))
        )
        .then(result => {
            if (result.status !== 200) {
                // 🛑 Mostrar errores con SweetAlert2
                Swal.fire({
                    title: '¡Error!',
                    html: result.body.error.replace(/\|/g, '<br>'),
                    icon: 'error',
                    confirmButtonText: 'OK'
                });
            } else {
                // ✅ Éxito, mostrar alerta y limpiar el formulario
                Swal.fire({
                    title: '¡Éxito!',
                    text: 'Formulario enviado correctamente.',
                    icon: 'success',
                    confirmButtonText: 'OK'
                }).then(() => {
                    form.reset(); // 🧹 Limpiar formulario SOLO si fue exitoso
                });
            }
        })
        .catch(() => {
            // ⚠️ Error inesperado al enviar
            Swal.fire({
                title: '¡Error!',
                text: 'Hubo un problema al enviar el formulario.',
                icon: 'error',
                confirmButtonText: 'OK'
            });
        });
    });
});

