import psycopg2
from flask import Flask, render_template, request, redirect, url_for, send_file
from graficas.grafica_barras import obtener_grafica_co2
from graficas.grafica_puntos import generar_grafica_evolucion
import logging
from datetime import datetime

class CustomFormatter(logging.Formatter):
    def formatTime(self, record, datefmt=None):
        # Obtiene la fecha y hora actual
        ct = datetime.fromtimestamp(record.created)
        if datefmt:
            # Formato definido por el usuario
            return ct.strftime(datefmt) + f"{int(record.msecs):03d}"
        else:
            # Formato por defecto
            return ct.strftime("%Y-%m-%d %H:%M:%S") + f".{int(record.msecs):03d}"

# Configuración del logging con el formato personalizado
formatter = CustomFormatter(
    fmt="%(asctime)s %(message)s",
    datefmt="%Y%m%d%H%M%S"
)

handler = logging.FileHandler("system.log")
handler.setFormatter(formatter)

logger = logging.getLogger()
logger.setLevel(logging.INFO)
logger.addHandler(handler)

app = Flask(__name__, template_folder="templates", static_folder="static")

def obtener_reportes_por_alcaldia(nombre_alcaldia):
    logging.info("EventoDSGE_01 cargReportes - se cargan los reportes de la base de datos")
    # Conexión a la base de datos
    conn = psycopg2.connect(
    dbname="proyecto_clima",
    user="postgres",
    password="9063",
    host="localhost",  
    port="5432"  
    )

    cursor = conn.cursor()
    try:
        # Crear un cursor
        cursor = conn.cursor()
        
        # Consulta para obtener los reportes de la alcaldía
        query = "SELECT * FROM reportes WHERE alcaldia = %s"
        
        # Ejecutar la consulta
        cursor.execute(query, (nombre_alcaldia,))
        
        # Obtener todos los resultados
        reportes = cursor.fetchall()
        
        # Devolver los resultados
        return reportes
    
    except Exception as e:
        logging.info("ErrorDSGE_01 ErrorObtRep - Se genero un error al cargar los reportes de las alcaldias")
        print(f"Error: {e}")
        return []
    
    finally:
        # Cerrar cursor y conexión
        cursor.close()
        conn.close()

@app.route('/agregar_denuncia', methods=['POST'])
def agregar_denuncia():
    logging.info("EventoDSGE_02 selecBotnAgre - se selecciono el boton de agregar denuncia para subirla a la base de datos")
    categoria = request.form['categoria']
    nombre = request.form['nombre']
    descripcion = request.form['descripcion']
    colonia = request.form['colonia']
    calle = request.form['calle']
    numero = request.form['numero']
    alcaldia = request.form['alcaldia']

    # Llamamos a la función para insertar los datos
    insertar_denuncia(categoria, nombre, descripcion, colonia, calle, numero, alcaldia)

    # Redirigir a la página de reportes
    return redirect(url_for('visualizar_reportes', nombre_alcaldia=alcaldia))

def insertar_denuncia(categoria, nombre, descripcion, colonia, calle, numero, alcaldia):
    logging.info("EventoDSGE_03 almDenuncia - se almacena la denuncia en la base de datos")
    try:
        # Conexión a la base de datos
        connection = psycopg2.connect(
            dbname="proyecto_clima",
            user="postgres",
            password="9063",
            host="localhost",  
            port="5432"  
            )
        
        cursor = connection.cursor()

        # Consulta SQL para insertar los datos
        query = """
        INSERT INTO reportes (categoria, nombre, descripcion, colonia, calle, numero, alcaldia)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        values = (categoria, nombre, descripcion, colonia, calle, numero, alcaldia)

        cursor.execute(query, values)
        connection.commit()

        print("Denuncia agregada exitosamente.")
    
    except Exception as error:
        logging.info("ErrorDSGE_00 ErrorGuarDen - Se genero un error al almacenar la denuncia")
        print(f"Error al insertar denuncia: {error}")
    finally:
        if connection:
            cursor.close()
            connection.close()


@app.route('/')
def index():
    return render_template('index_principal.html')

@app.route('/nuevo_reporte')
def nuevo_reporte():
    logger.info("EventoDSGE04 selecNuevaDen - Presiona el boton para abrir el formulario y agregar nueva denuncia")

    return render_template('nuevo_reporte.html')

@app.route('/visualizar_reportes/<nombre_alcaldia>')
def visualizar_reportes(nombre_alcaldia):
    logging.info(f"EventoDSGE_09 selectAlcal - Se selecciono una alcaldia en el mapa")
    logger.info("EventoDSGE_00 mostReportes - se muestran los reportes de la alcaldia seleccionada")
    reportes = obtener_reportes_por_alcaldia(nombre_alcaldia)
    return render_template('visualizar_reportes.html', nombre_alcaldia=nombre_alcaldia, reportes=reportes)

@app.route('/grafica_co2/<int:anio>')
def grafica_co2(anio):
    logger.info("EventoDSGE05 cargaGraficas - Presiona el boton de las graficas de co2")
    img_io = obtener_grafica_co2(anio)  # Llamamos a la función que genera la gráfica
    return send_file(img_io, mimetype='image/png')

@app.route('/grafica_evolucion')
def grafica_evolucion():
    logger.info("EventoDSGE06 cargaGrafiEvo - Presiona el boton de la grafica de evolucion")
    archivo_imagen = generar_grafica_evolucion()
    if archivo_imagen:
        return send_file(archivo_imagen, mimetype='image/png')
    return "Error al generar la gráfica", 500

if __name__ == '__main__':
    app.run()