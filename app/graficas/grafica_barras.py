# /grafica/generar_grafica.py
import psycopg2
import matplotlib.pyplot as plt
import io
import logging

def obtener_grafica_co2(anio):
    logging.info("EventoDSGE_07 cargDatosCo - Se cargan los datos para generar la grafica de co2")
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

        # Consulta para obtener los datos de la tabla co2_lineas
        query = f"SELECT mes, valor_prom FROM co2_lineas WHERE año = {anio} ORDER BY mes;"
        cursor.execute(query)

        # Recuperar los resultados
        resultados = cursor.fetchall()

        # Separar datos en listas
        meses = [fila[0] for fila in resultados]
        valores = [fila[1] for fila in resultados]

        # Crear gráfica de barras
        plt.figure(figsize=(10, 6))
        plt.bar(meses, valores, color=(0.5, 0.2, 0.7, 0.3))
        plt.xlabel('Mes')
        plt.ylabel('Valor Promedio de CO2')
        plt.title(f'Valores Promedio de CO2 por Mes en {anio}')
        plt.xticks(rotation=45)
        plt.tight_layout()

        # Guardar la gráfica en un buffer de memoria en lugar de un archivo físico
        img_io = io.BytesIO()
        plt.savefig(img_io, format='png')
        img_io.seek(0)

        return img_io  # Devolvemos el buffer con la imagen

    except Exception as e:
        logging.info("ErrorDSGE_02 ErrorCargDatosCo2 - Se genero un error al cargar los datos de co2")
        return f"Error: {e}"

    finally:
        # Cerrar conexión a la base de datos
        cursor.close()
        conn.close()
