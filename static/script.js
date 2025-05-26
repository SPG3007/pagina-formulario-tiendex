document.getElementById("contactoForm").addEventListener("submit", function(e) {
    e.preventDefault();

    const cedula = document.getElementById("cedula").value.trim();
    const nombre = document.getElementById("nombre").value.trim();
    const telefono = document.getElementById("telefono").value.trim();
    const correo = document.getElementById("correo").value.trim();
    const direccion = document.getElementById("direccion").value.trim();
    const tipo = document.getElementById("tipo").value;

    const datos = { cedula, nombre, telefono, correo, direccion, tipo };

    fetch("/enviar", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(datos)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            Swal.fire("Éxito", data.mensaje, "success");
            document.getElementById("contactoForm").reset();
        } else {
            Swal.fire("Error", data.errores.join("<br>"), "error");
        }
    })
    .catch(error => {
        Swal.fire("Error", "Ocurrió un error al enviar el formulario", "error");
    });
});