function filtrarPorCategoria() {
    const categoriaSeleccionada = document.getElementById('categoria').value;
    const denuncias = document.querySelectorAll('.denuncia');
    
    denuncias.forEach(denuncia => {
        const categoria = denuncia.querySelector('.categoria').textContent;
        if (categoriaSeleccionada === "Todos" || categoria.includes(categoriaSeleccionada)) {
            denuncia.style.display = 'block';
        } else {
            denuncia.style.display = 'none';
        }
    });
}
