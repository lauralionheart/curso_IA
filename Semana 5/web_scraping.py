import requests
from bs4 import BeautifulSoup
import string # Aunque no se usa directamente, es buena práctica mantener las importaciones necesarias.

# =============================================================================
# MÓDULO WEB SCRAPING DE WIKIPEDIA
# =============================================================================

# Paso 1: Obtener la URL del Artículo de Wikipedia
def get_wikipedia_page(topic):
    """
    Construye la URL de Wikipedia y descarga el contenido HTML.

    Args:
        topic (str): El tema de búsqueda introducido por el usuario.
        
    Returns:
        str or None: El texto HTML de la página si la descarga es exitosa (código 200),
                     o None en caso de error.
    """
    
    headers = {
        # Es recomendable usar una cadena que identifique la aplicación o correo de contacto
        # en cumplimiento con las políticas de raspado de Wikipedia.
        'User-Agent': 'MiAplicacionDeScraping/1.0 (Contacto: tu_email@ejemplo.com)' 
        # O una cadena común de navegador si el anterior falla:
        # 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    
    
    
    # Formatear el tema para la URL: reemplaza espacios por guiones bajos,
    # que es el formato estándar de Wikipedia.
    formatted_topic = topic.replace(' ', '_')
    url = f"https://en.wikipedia.org/wiki/{formatted_topic}"
    
    try:
        # Realiza la petición GET para descargar la página.
        response = requests.get(url, headers=headers)
        
        # Verifica si la petición fue exitosa (código de estado 200).
        if response.status_code == 200:
            return response.text
        else:
            # Imprime el error si no se pudo recuperar la página.
            print(f"❌ Falló la obtención de datos. Código de estado: {response.status_code}. Revisa el tema e inténtalo de nuevo.")
            return None
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")
        return None


# -----------------------------------------------------------------------------
# Paso 2: Extraer Título del Artículo
# -----------------------------------------------------------------------------
def get_article_title(soup):
    """
    Extrae el título del artículo, que generalmente está en la etiqueta <h1>.

    Args:
        soup (BeautifulSoup object): El objeto BeautifulSoup que contiene el HTML.
        
    Returns:
        str: El texto del título.
    """
    # Encuentra la primera etiqueta <h1> y extrae su texto.
    title_element = soup.find('h1')
    return title_element.text if title_element else "Título no encontrado"


# -----------------------------------------------------------------------------
# Paso 3: Extraer Resumen del Artículo
# -----------------------------------------------------------------------------
def get_article_summary(soup):
    """
    Extrae el primer párrafo no vacío del artículo, que suele ser el resumen.

    Args:
        soup (BeautifulSoup object): El objeto BeautifulSoup.
        
    Returns:
        str: El texto del primer párrafo o un mensaje si no se encuentra.
    """
    # Encuentra todas las etiquetas de párrafo <p>.
    paragraphs = soup.find_all('p')
    
    # Itera sobre los párrafos para encontrar el primero que tenga contenido.
    for para in paragraphs:
        # .strip() elimina espacios en blanco y saltos de línea al inicio/final.
        if para.text.strip():
            return para.text.strip()
            
    return "No se encontró un resumen"


# -----------------------------------------------------------------------------
# Paso 4: Extraer Encabezados (Headings)
# -----------------------------------------------------------------------------
def get_headings(soup):
    """
    Extrae los textos de los encabezados (h2, h3, h4) del artículo.

    Args:
        soup (BeautifulSoup object): El objeto BeautifulSoup.
        
    Returns:
        list: Una lista de cadenas con los textos de los encabezados.
    """
    # Comprensión de lista: Busca todas las etiquetas <h2>, <h3> y <h4>.
    # Para cada una, extrae el texto y elimina espacios/saltos de línea (.strip()).
    headings = [heading.text.strip() 
                for heading in soup.find_all(['h2', 'h3', 'h4'])]
    
    return headings


# -----------------------------------------------------------------------------
# Paso 5: Extraer Enlaces Relacionados
# -----------------------------------------------------------------------------
def get_related_links(soup):
    """
    Extrae hasta 5 enlaces internos de Wikipedia que no son archivos o imágenes.

    Args:
        soup (BeautifulSoup object): El objeto BeautifulSoup.
        
    Returns:
        list: Una lista de URL absolutas de los primeros 5 enlaces relacionados únicos.
    """
    links = []
    
    # 1. Buscar todas las etiquetas de ancla <a> que tengan un atributo href.
    for a_tag in soup.find_all('a', href=True):
        href = a_tag['href']
        
        # 2. Aplicar criterios de filtrado:
        # a) El enlace debe ser un enlace interno de Wikipedia (/wiki/).
        # b) El enlace NO debe contener dos puntos (':'), lo que típicamente filtra
        #    enlaces a archivos, categorías, o metadatos de Wikipedia.
        if href.startswith('/wiki/') and ":" not in href:
            # 3. Construir la URL completa (absoluta) y añadirla.
            links.append(f"https://en.wikipedia.org{href}")
    
    # 4. Eliminar duplicados y limitar la lista:
    # set(links): Convierte la lista a conjunto para eliminar URLs duplicadas.
    # list(...): Vuelve a convertir a lista.
    # [:5]: Selecciona solo los primeros 5 enlaces únicos.
    return list(set(links))[:5]


# -----------------------------------------------------------------------------
# Paso 6: Programa Principal
# -----------------------------------------------------------------------------
def main():
    """
    Función principal que ejecuta el flujo del programa: pide el tema, 
    extrae datos y los muestra en la consola.
    """
    # 1. Solicita el tema y limpia la entrada de espacios extra.
    topic = input("🔍 Introduce un tema para buscar en Wikipedia: ").strip()
    
    # 2. Descarga el contenido HTML de la página.
    page_content = get_wikipedia_page(topic)

    # 3. Procesa el contenido solo si la descarga fue exitosa.
    if page_content:
        # Inicializa Beautiful Soup para analizar el HTML.
        soup = BeautifulSoup(page_content, 'html.parser')
        
        # Llama a las funciones de extracción de datos.
        title = get_article_title(soup)
        summary = get_article_summary(soup)
        headings = get_headings(soup)
        related_links = get_related_links(soup)
        
        # 4. Muestra los resultados en la consola.
        print("\n" + "="*40)
        print(f"--- 📰 Detalles del Artículo de Wikipedia ---")
        print("="*40)
        
        print(f"\n✨ Título: {title}")
        print(f"\n📝 Resumen: {summary}")
        
        print(f"\n--- Encabezados (Top {len(headings[:5])}) ---")
        # Itera sobre los primeros 5 encabezados (headings[:5]).
        for heading in headings[:5]:
            print(f"- {heading}")
        
        print(f"\n--- 🔗 Enlaces Relacionados (Top {len(related_links)}) ---")
        # Itera sobre los enlaces relacionados encontrados.
        for link in related_links:
            print(f"- {link}")
        
        print("\n" + "="*40)

# -----------------------------------------------------------------------------
# Ejecutar el Programa
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    main()