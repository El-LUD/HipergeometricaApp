"""
CONFIGURACIÓN DE LA APLICACIÓN

Archivo centralizado con todas las configuraciones de la aplicación.
Aquí puedes modificar parámetros globales sin alterar el código principal.
"""

# ==================== CONFIGURACIÓN DE INTERFAZ ====================

# Ventana principal
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
WINDOW_TITLE = "Control de Calidad en Fábrica"

# Colores de la aplicación (Hex)
COLORES = {
    'primario': '#2E86AB',      # Azul oscuro
    'secundario': '#A23B72',    # Púrpura
    'acento': '#F18F01',        # Naranja
    'error': '#C73E1D',         # Rojo
    'exito': '#2D6A4F',         # Verde
    'neutro': '#6A4C93'         # Gris-púrpura
}

# Estilos de fuente
ESTILOS_FUENTE = {
    'titulo': {'size': 28, 'weight': 'bold'},
    'subtitulo': {'size': 16, 'weight': 'bold'},
    'encabezado': {'size': 14, 'weight': 'bold'},
    'normal': {'size': 11},
    'pequeño': {'size': 9}
}

# Bordes y espaciado
RADIO_ESQUINA = 10
PADDING_CONTENEDOR = 20
ESPACIADO = 15

# ==================== CONFIGURACIÓN DE BASE DE DATOS ====================

# Ruta de la base de datos
RUTA_BASE_DATOS = "database/calidad.db"

# Límite de registros en consultas
LIMITE_HISTORIAL_DEFECTO = 100
LIMITE_CONSULTAS = 50

# ==================== CONFIGURACIÓN DE REPORTES ====================

# Directorio de reportes por defecto
DIRECTORIO_REPORTES = "reports"

# Directorio del usuario para guardar PDFs (se abre por defecto en el diálogo)
# Comentar/descomentar según preferencia
import os
DIRECTORIO_USUARIO_DESCARGAS = os.path.expanduser("~/Documents")  # Carpeta Documentos del usuario
DIRECTORIO_USUARIO_ESCRITORIO = os.path.expanduser("~/Desktop")    # Carpeta Escritorio del usuario

# Usar uno de los anteriores o definir otro
DIRECTORIO_PDF_USUARIO = DIRECTORIO_USUARIO_DESCARGAS  # Cambiar a DIRECTORIO_USUARIO_ESCRITORIO si prefieres

# Tamaño de página PDF
TAMAÑO_PAGINA_PDF = "letter"  # "letter" o "A4"

# Resolución de imágenes
DPI_GRAFICAS = 100
DPI_PDF = 300

# ==================== CONFIGURACIÓN DE GRÁFICAS ====================

# Tamaño de figura por defecto
TAMAÑO_FIGURA_GRAFICA = (10, 6)

# Colores para gráficas (Hex)
COLORES_GRAFICAS = {
    'principal': '#2E86AB',
    'secundario': '#A23B72',
    'acento': '#F18F01',
    'neutro': '#C73E1D'
}

# ==================== VALIDACIÓN ====================

# Límites de parámetros
LIMITE_MINIMO_N = 1
LIMITE_MAXIMO_N = 100000
LIMITE_MINIMO_K = 0
LIMITE_MINIMO_n = 1
LIMITE_MAXIMO_n_RELATIVO = 1.0  # n como proporción de N

# Precisión decimal en resultados
DECIMALES_PROBABILIDAD = 6
DECIMALES_ESTADISTICOS = 4

# ==================== MENSAJES ====================

MENSAJES = {
    'titulo_app': 'Control de Calidad en Fábrica',
    'subtitulo_app': 'Análisis de Defectos usando Distribución Hipergeométrica',
    'campos_requeridos': 'Por favor completa todos los campos',
    'valores_numericos': 'Por favor ingresa valores numéricos válidos',
    'parametros_invalidos': 'Los parámetros de la distribución son inválidos',
    'calculo_exitoso': 'Cálculo realizado correctamente',
    'tabla_generada': 'Tabla generada correctamente',
    'grafica_generada': 'Gráfica generada correctamente',
    'simulacion_completada': 'Simulación completada exitosamente',
    'pdf_exportado': 'Reporte PDF exportado correctamente',
    'historial_limpiado': 'Historial limpiado correctamente'
}

# ==================== CONFIGURACIÓN DE DESARROLLO ====================

# Modo debug
DEBUG = False

# Imprimir logs en consola
LOGS_CONSOLA = True

# Limpiar archivos temporales al salir
LIMPIAR_TEMPORALES = False

# ==================== FUNCIONES DE UTILIDAD ====================

def obtener_color(tipo: str) -> str:
    """
    Obtiene un color de la configuración.
    
    Args:
        tipo (str): Tipo de color ('primario', 'secundario', etc.)
    
    Returns:
        str: Código hexadecimal del color
    """
    return COLORES.get(tipo, COLORES['primario'])


def obtener_mensaje(clave: str) -> str:
    """
    Obtiene un mensaje de configuración.
    
    Args:
        clave (str): Clave del mensaje
    
    Returns:
        str: Texto del mensaje
    """
    return MENSAJES.get(clave, "Mensaje no encontrado")


def log(mensaje: str, tipo: str = "info"):
    """
    Registra un mensaje en el log.
    
    Args:
        mensaje (str): Mensaje a registrar
        tipo (str): Tipo de log ('info', 'warning', 'error')
    """
    if LOGS_CONSOLA:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        prefijo = f"[{timestamp}] [{tipo.upper()}] "
        print(f"{prefijo}{mensaje}")


from datetime import datetime
