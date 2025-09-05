document.addEventListener('DOMContentLoaded', () => {
    const map = L.map('map').setView([19.4326, -99.1332], 10); // Centro de CDMX

    // Agregar un fondo en blanco (sin calles)
    L.tileLayer('', {
        attribution: 'Mapa de alcaldías de CDMX',
    }).addTo(map);

    // Cargar las delimitaciones de las alcaldías
    fetch('/static/js/alcaldias.json')
        .then((response) => response.json())
        .then((data) => {
            L.geoJSON(data, {
                style: (feature) => ({
                    className: 'alcaldia', // Asigna la clase CSS
                    fillColor: 'lightblue',
                    color: '#000',
                    weight: 1,
                }),
                onEachFeature: (feature, layer) => {
                    // Calcula el área aproximada de la alcaldía usando los límites
                    const area = Math.abs(layer.getBounds().getNorthEast().lat - layer.getBounds().getSouthWest().lat) *
                                 Math.abs(layer.getBounds().getNorthEast().lng - layer.getBounds().getSouthWest().lng);
                
                    // Ajusta el tamaño del texto dinámicamente (ejemplo de escalado)
                    let fontSize = 10; // Tamaño base
                    if (area < 0.01) fontSize = 6; // Alcaldías pequeñas
                    else if (area > 0.05) fontSize = 10; // Alcaldías grandes
                
                    layer.on('mouseover', function () {
                        this.setStyle({
                            fillColor: 'green',
                        });
                        this.bringToFront(); // Eleva el polígono
                    });
            
                    layer.on('mouseout', function () {
                        this.setStyle({
                            fillColor: '#9d0c16',
                        });
                    });
            
                    
                    layer.on('click', function () {
                        const nombreAlcaldia = feature.properties.NOMGEO;
                        // Abre la página en una nueva pestaña
                        window.open(`/visualizar_reportes/${nombreAlcaldia}`, '_blank');
                    });
                    
                
            
                    // Nombres de alcaldías como etiquetas
                    const center = layer.getBounds().getCenter(); // Centro del polígono
                    L.marker(center, {
                        icon: L.divIcon({
                            className: 'alcaldia-label',
                            html: `<span style="font-size: ${fontSize}px;">${feature.properties.NOMGEO}</span>`,
                        }),
                    }).addTo(map);
                },
            }).addTo(map);
    })
})           