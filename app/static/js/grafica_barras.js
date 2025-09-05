
function cargarGrafica(año) {
    // Solicitar la gráfica al servidor para el año seleccionado
    fetch(`/grafica_co2/${año}`)
        .then(response => response.blob())
        .then(imageBlob => {
            // Crear un objeto URL para la imagen y actualizar el src de la etiqueta img
            const imageUrl = URL.createObjectURL(imageBlob);
            document.getElementById('grafica_co2').src = imageUrl;
        })
        .catch(error => {
            console.error('Error al cargar la gráfica:', error);
        });
}

function cargarGraficaEvolucion() {
    fetch('/grafica_evolucion')
        .then(response => response.blob())
        .then(imageBlob => {
            const imageUrl = URL.createObjectURL(imageBlob);
            document.getElementById('grafica_evolucion').src = imageUrl;
        })
        .catch(error => console.error('Error al cargar la gráfica de evolución:', error));
}