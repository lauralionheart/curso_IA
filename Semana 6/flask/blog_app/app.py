from flask import Flask, render_template # Importa las librerías necesarias

# Crea la instancia de la aplicación Flask.
# __name__ ayuda a Flask a determinar la raíz de la aplicación para encontrar archivos.
app = Flask(__name__) 


# Lista de diccionarios que simula la base de datos de los posts.
# Cada diccionario es un 'post' con atributos.
posts = [
    {"id":1, "title":"Primer Post", "content": "This is my first blog post."},
    {"id":2, "title":"Segundo Post", "content": "Another day, another post"}
]

# Decorador @app.route('/'): Define la URL para esta función.
@app.route('/') 
def home():
    """
    Función de vista para la página de inicio.
    Maneja la ruta principal (root).
    """
    # render_template: Es la clave de Flask. Carga un archivo HTML (index.html).
    # posts=posts: Envía la lista de Python 'posts' al template Jinja2,
    # donde será accesible bajo el nombre de variable 'posts'.
    return render_template('index.html', posts=posts)

# Ruta Dinámica: Permite URLs variables (ej: /post/1, /post/2).
# <int:post_id> indica que la parte variable debe ser tratada como un entero.
@app.route('/post/<int:post_id>') 
def post_detail(post_id):
    """
    Función de vista para mostrar los detalles de un post individual.
    Recibe el post_id de la URL.
    """
    # Lógica de Búsqueda: Busca el post cuyo "id" coincide con el 'post_id' de la URL.
    # next(): Encuentra el primer elemento que cumple la condición.
    # El 'None' final significa que si no lo encuentra, devuelve None.
    post = next((post for post in posts if post["id"] == post_id), None)
    
    # Comprueba si el post fue encontrado.
    if post:
        # Renderiza 'post.html' y le pasa el diccionario del post encontrado.
        return render_template("post.html", post=post)
    
    # Si el post no se encuentra, devuelve un mensaje de error 404.
    return "<h1>Post Not Found</h1>", 404

# Bloque estándar de Flask para iniciar el servidor.
if __name__ == '__main__':
    # app.run(debug=True): Inicia el servidor de desarrollo.
    # debug=True recarga el servidor automáticamente con los cambios.
    app.run(debug=True)