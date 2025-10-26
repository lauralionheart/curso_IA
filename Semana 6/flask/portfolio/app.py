from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy 

# ----------------- CONFIGURACIÓN DE LA APLICACIÓN -----------------
app = Flask(__name__)
# Clave secreta: Necesaria para gestionar sesiones y el sistema de mensajes "flash".
app.secret_key = "your_secret_key" 

# Configuración de la base de datos
# SQLALCHEMY_DATABASE_URI: Indica que usaremos SQLite y guardaremos los datos en un archivo 'portfolio.db'.
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portfolio.db' 
# Desactiva una característica antigua de seguimiento de modificaciones para ahorrar recursos.
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False 
# Inicializa la extensión SQLAlchemy y la vincula a la aplicación Flask.
db = SQLAlchemy(app) 

# ----------------- MODELO DE BASE DE DATOS -----------------
# El modelo (clase Project) representa la estructura de una tabla en la base de datos.
class Project(db.Model):
    # Columna ID: Clave primaria (identificador único), autoincrementable.
    id = db.Column(db.Integer, primary_key=True)
    # Columna Título: Cadena de hasta 100 caracteres, obligatoria (no puede ser nula).
    title = db.Column(db.String(100), nullable=False)
    # Columna Descripción: Texto largo, obligatorio.
    description = db.Column(db.Text, nullable=False)
    # Columna Imagen: Ruta o URL de la imagen.
    image = db.Column(db.String(200), nullable=False)
    # Columna Link: Enlace al proyecto o repositorio.
    link = db.Column(db.String(200), nullable=False)


# ----------------- INICIALIZACIÓN DE LA BASE DE DATOS ----------------- 
# El bloque app_context() es necesario para que Flask-SQLAlchemy sepa a qué aplicación pertenece.
with app.app_context():
    # Crea las tablas en la base de datos (el archivo portfolio.db) si no existen.
    db.create_all()


# ----------------- RUTAS DE LA APLICACIÓN (VISTAS) -----------------

# Ruta Home (/)
@app.route("/")
def home():
    # Consulta la base de datos: obtiene todos los objetos Project.
    projects = Project.query.all()
    # Renderiza la plantilla HTML y le pasa la lista de proyectos.
    return render_template("index.html", projects=projects) 

# Ruta Proyectos (/projects)
@app.route("/projects")
def projects():
    # Consulta la base de datos (similar a home).
    projects = Project.query.all()
    # Renderiza la plantilla específica de la página de proyectos.
    return render_template("projects.html", projects=projects)

# Ruta About (/about)
# Nota: Corregí el decorador. Debe ser @app.route("/about").
@app.route("/about")
def about():
    # Renderiza la plantilla estática "about.html".
    return render_template("about.html")

# Ruta Contactos (/contact)
# Acepta peticiones GET (ver la página) y POST (enviar el formulario).
@app.route("/contact", methods=['GET','POST'])
def contact():
    # Si la petición es POST, el usuario ha enviado datos del formulario.
    if request.method == 'POST':
        # Obtiene los datos enviados por el formulario.
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        # Validación básica: comprueba si algún campo está vacío.
        if not name or not email or not message:
            # Muestra un mensaje de error usando el sistema 'flash'.
            flash("Debes rellenar todos los campos", 'error')
        else:
            # Muestra un mensaje de éxito.
            flash("Mensaje enviado con éxito!", 'éxito')
            # Redirige al usuario a la página de inicio después del envío.
            return redirect(url_for('home')) 
            
    # Si la petición es GET, o si la validación falló, muestra el formulario.
    return render_template('contact.html')

# ----------------- EJECUCIÓN DEL SERVIDOR -----------------
# Bloque de seguridad: Asegura que el servidor se ejecute solo si el archivo es el principal.
if __name__ == '__main__':
    # Inicia el servidor de desarrollo de Flask.
    # debug=True: Permite la recarga automática al guardar y muestra errores detallados.
    app.run(debug=True)