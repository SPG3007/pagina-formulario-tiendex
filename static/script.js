document.addEventListener("DOMContentLoaded", function () {
    document.getElementById("contactForm").addEventListener("submit", async function (event) {
        event.preventDefault();

        let data = {
            cedula: document.getElementById("cedula").value.trim(),
            nombre: document.getElementById("nombre").value.trim(),
            telefono: document.getElementById("telefono").value.trim(),
            correo: document.getElementById("correo").value.trim(),
            direccion: document.getElementById("direccion").value.trim(),
            tipo: document.getElementById("tipo").value
        };

        let response = await fetch("/formulario", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        let mensajeDiv = document.getElementById("mensaje");
        mensajeDiv.innerHTML = "";

        if (response.ok) {
            let result = await response.json();
            mensajeDiv.innerHTML = `<div class="alert alert-success">${result.mensaje}</div>`;
        } else {
            let errorResult = await response.json();
            mensajeDiv.innerHTML = `<div class="alert alert-danger">${errorResult.errores.join("<br>")}</div>`;
        }
    });
});

