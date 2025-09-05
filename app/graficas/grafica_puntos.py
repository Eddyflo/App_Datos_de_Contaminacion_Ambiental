import psycopg2
import matplotlib.pyplot as plt
import numpy as np
import logging

# Diccionario para convertir los meses de nombre a número
meses_dict = {
    'Enero': 1, 'Febrero': 2, 'Marzo': 3, 'Abril': 4, 'Mayo': 5, 'Junio': 6,
    'Julio': 7, 'Agosto': 8, 'Septiembre': 9, 'Octubre': 10, 'Noviembre': 11, 'Diciembre': 12
}

def generar_grafica_evolucion():
    logging.info("EventoDSGE_08 cargDatosComp - se cargan los datos de la grafica de comparativa")
    # Configuración de la conexión a la base de datos
    conn = psycopg2.connect(
        dbname="proyecto_clima",
        user="postgres",
        password="9063",
        host="localhost",
        port="5432"
    )

    try:
        # Crear cursor para ejecutar consultas
        cursor = conn.cursor()

        # Consulta para obtener los promedios de CO2 por mes y año
        query = """
            SELECT año, mes, AVG(valor_prom) 
            FROM co2_lineas 
            WHERE año BETWEEN 2019 AND 2024
            GROUP BY año, mes
            ORDER BY mes, año;
        """
        cursor.execute(query)

        # Recuperar los resultados
        resultados = cursor.fetchall()

        # Crear un diccionario para almacenar los valores de CO2 por año
        datos_co2 = {año: [0] * 12 for año in range(2019, 2025)}

        # Llenar el diccionario con los promedios de CO2
        for fila in resultados:
            año, mes, valor_prom = fila
            mes = meses_dict[mes]  # Convertir el nombre del mes a número
            datos_co2[año][mes - 1] = valor_prom  # mes - 1 porque los índices de lista empiezan en 0

        # Crear la gráfica de líneas
        plt.figure(figsize=(10, 6))
        for año in range(2019, 2025):
            plt.plot(range(1, 13), datos_co2[año], label=str(año), marker='o')

        # Etiquetas y título
        plt.xlabel('Mes')
        plt.ylabel('Promedio CO2')
        plt.title('Promedio de CO2 por Mes (2019-2024)')
        plt.xticks(np.arange(1, 13), ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 
                                      'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre'])
        plt.legend(title="Años")
        plt.tight_layout()

        # Guardar la gráfica en un archivo para enviarla
        archivo_salida = 'c:/Users/eduar/OneDrive/Escritorio/PROYECTO_CLIMA/app/static/grafica_co2_evolucion.png'
        plt.savefig(archivo_salida)
        plt.close()

        return archivo_salida

    except Exception as e:
        logging.info("ErrorDSGE_03 ErrorCargDatosComp - Se genero un error al cargar los datos de todo el año")
        print(f"Error: {e}")
        return None
    finally:
        # Cerrar conexión a la base de datos
        cursor.close()
        conn.close()
