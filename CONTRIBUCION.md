# 🔧 Guía de Desarrollo

## Instrucciones para Desarrolladores

Este documento es para desarrolladores que deseen modificar, extender o mejorar el sistema de Control de Calidad en Fábrica.

---

## 📋 Tabla de Contenidos

1. [Configuración del Entorno](#configuración-del-entorno)
2. [Estructura del Código](#estructura-del-código)
3. [Estándares de Código](#estándares-de-código)
4. [Cómo Agregar Nuevas Características](#cómo-agregar-nuevas-características)
5. [Pruebas](#pruebas)
6. [Documentación](#documentación)

---

## Configuración del Entorno

### 1. Clonar el Repositorio
```bash
git clone <url-repositorio>
cd HipergeometricaApp
```

### 2. Crear Entorno Virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependencias de Desarrollo
```bash
pip install -r requirements.txt

# Opcional: Herramientas de desarrollo
pip install pylint pytest black flake8
```

---

## Estructura del Código

```
HipergeometricaApp/
├── main.py                  # Punto de entrada
├── config.py               # Configuración centralizada
├── requirements.txt        # Dependencias
├── README.md              # Documentación principal
├── GUIA_RAPIDA.md         # Guía de uso rápido
├── EJEMPLOS.py            # Ejemplos de código
├── CONTRIBUCION.md        # Este archivo
│
├── views/                 # Interfaz gráfica
│   ├── __init__.py
│   ├── inicio.py         # Pantalla principal
│   └── historial.py      # Pantalla de historial
│
├── services/             # Lógica de negocio
│   ├── __init__.py
│   ├── hipergeometrica.py    # Cálculos matemáticos
│   ├── database.py           # Gestión de BD
│   ├── grafica.py            # Gráficas
│   └── pdf.py                # Reportes PDF
│
├── database/             # Datos
│   └── calidad.db       # Base de datos SQLite
│
├── reports/             # Reportes generados
│   ├── *.pdf           # PDFs
│   └── *.png           # Gráficas
│
└── assets/              # Recursos
    └── (imágenes, etc.)
```

### Responsabilidad de cada módulo

| Módulo | Responsabilidad |
|--------|-----------------|
| `main.py` | Punto de entrada, inicialización |
| `config.py` | Configuración centralizada |
| `views/inicio.py` | Interfaz principal |
| `views/historial.py` | Gestión de historial |
| `services/hipergeometrica.py` | Cálculos estadísticos |
| `services/database.py` | Persistencia de datos |
| `services/grafica.py` | Visualizaciones |
| `services/pdf.py` | Generación de reportes |

---

## Estándares de Código

### Estilo de Código

Seguimos **PEP 8** para Python:

```python
# ✓ CORRECTO
def calcular_media(self) -> float:
    """Calcula la media de la distribución."""
    resultado = self.n * (self.K / self.N)
    return resultado

# ✗ INCORRECTO
def CalcularMedia(self):
    resultado=self.n*(self.K/self.N)
    return resultado
```

### Docstrings

Todos los módulos, clases y funciones deben tener docstrings:

```python
def probabilidad_exacta(self, x: int) -> float:
    """
    Calcula P(X = x): Probabilidad exacta.
    
    Args:
        x (int): Cantidad de defectuosos
    
    Returns:
        float: Probabilidad
    
    Raises:
        ValueError: Si x es inválido
    """
```

### Type Hints

Siempre usa type hints:

```python
# ✓ CORRECTO
def guardar_analisis(self, N: int, K: int, n: int) -> int:
    pass

# ✗ INCORRECTO
def guardar_analisis(self, N, K, n):
    pass
```

### Nombres de Variables

- Usa nombres descriptivos en español o inglés (consistente)
- Usa snake_case para variables y funciones
- Usa UPPER_CASE para constantes

```python
# ✓
media = self.calcular_media()
LIMITE_MAXIMO = 1000
def obtener_historial(self):
    pass

# ✗
m = self.cm()
limiteMax = 1000
def getHistory(self):
    pass
```

### Longitud de Líneas

- Máximo 100 caracteres por línea
- Máximo 50 líneas por función (idealmente 20-30)

```python
# ✓
resultado_texto = (
    f"Media: {media:.4f}\n"
    f"Varianza: {varianza:.6f}\n"
    f"Desviación: {desv_est:.6f}"
)

# ✗
resultado_texto = f"Media: {media:.4f}\nVarianza: {varianza:.6f}\nDesviación: {desv_est:.6f}"
```

---

## Cómo Agregar Nuevas Características

### 1. Agregar una Nueva Función Estadística

**Archivo**: `services/hipergeometrica.py`

```python
def nueva_metrica(self) -> float:
    """
    Calcula una nueva métrica.
    
    Returns:
        float: Valor de la métrica
    """
    # Implementar cálculo
    resultado = self.algo_complejo()
    return resultado
```

### 2. Agregar una Nueva Opción de Base de Datos

**Archivo**: `services/database.py`

```python
def obtener_por_criterio(self, criterio: str) -> List[Dict]:
    """
    Obtiene registros por criterio personalizado.
    
    Args:
        criterio (str): Criterio de búsqueda
    
    Returns:
        List[Dict]: Registros encontrados
    """
    conexion = self.obtener_conexion()
    cursor = conexion.cursor()
    
    try:
        # Usar ? para evitar inyección SQL
        cursor.execute("SELECT * FROM analisis WHERE ...", (criterio,))
        resultados = cursor.fetchall()
        return [dict(fila) for fila in resultados]
    finally:
        conexion.close()
```

### 3. Agregar un Nuevo Botón en la Interfaz

**Archivo**: `views/inicio.py`

```python
def build(self):
    # ...
    
    btn_nueva_funcion = ft.ElevatedButton(
        text="✨ Nueva Función",
        on_click=self.nueva_funcion,
        width=250,
        height=45,
        bgcolor="#2E86AB",
        color="white",
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10))
    )
    
    # Agregar al contenedor de botones
    container_botones.controls.append(btn_nueva_funcion)
    
    # ...

def nueva_funcion(self, e: ft.ControlEvent):
    """Maneja el evento del nuevo botón."""
    try:
        # Implementar lógica
        pass
    except Exception as ex:
        self.mostrar_alerta("Error", f"Error: {str(ex)}")
```

### 4. Agregar un Nuevo Tipo de Gráfica

**Archivo**: `services/grafica.py`

```python
def generar_grafica_personalizada(self, datos: list,
                                  titulo: str = "Mi Gráfica",
                                  guardar_ruta: str = None) -> Figure:
    """
    Genera una gráfica personalizada.
    
    Args:
        datos (list): Datos para graficar
        titulo (str): Título de la gráfica
        guardar_ruta (str): Ruta donde guardar
    
    Returns:
        Figure: Figura de Matplotlib
    """
    fig, ax = plt.subplots(figsize=self.tamaño_figura, dpi=self.dpi)
    
    # Crear gráfica
    ax.plot(datos)
    ax.set_title(titulo)
    
    if guardar_ruta:
        fig.savefig(guardar_ruta, dpi=self.dpi, bbox_inches='tight')
    
    return fig
```

---

## Pruebas

### Estructura de Pruebas

Crea un directorio `tests/` con archivos de prueba:

```
tests/
├── __init__.py
├── test_hipergeometrica.py
├── test_database.py
├── test_grafica.py
└── test_pdf.py
```

### Ejemplo de Prueba

**Archivo**: `tests/test_hipergeometrica.py`

```python
import unittest
from services.hipergeometrica import DistribucionHipergeometrica

class TestDistribucion(unittest.TestCase):
    
    def setUp(self):
        """Configuración previa a cada test."""
        self.dist = DistribucionHipergeometrica(100, 15, 20)
    
    def test_validacion_parametros(self):
        """Prueba la validación de parámetros."""
        self.assertTrue(self.dist.validar_parametros())
    
    def test_probabilidad_exacta(self):
        """Prueba el cálculo de probabilidad exacta."""
        prob = self.dist.probabilidad_exacta(3)
        self.assertGreaterEqual(prob, 0)
        self.assertLessEqual(prob, 1)
    
    def test_media(self):
        """Prueba el cálculo de la media."""
        media = self.dist.calcular_media()
        esperada = 20 * (15 / 100)
        self.assertAlmostEqual(media, esperada, places=4)
    
    def test_parametros_invalidos(self):
        """Prueba con parámetros inválidos."""
        dist_invalida = DistribucionHipergeometrica(100, 150, 20)
        self.assertFalse(dist_invalida.validar_parametros())

if __name__ == '__main__':
    unittest.main()
```

### Ejecutar Pruebas

```bash
# Ejecutar todas las pruebas
python -m pytest tests/

# Ejecutar un archivo específico
python -m pytest tests/test_hipergeometrica.py

# Ejecutar una prueba específica
python -m pytest tests/test_hipergeometrica.py::TestDistribucion::test_media

# Con cobertura
pip install coverage
coverage run -m pytest tests/
coverage report
```

---

## Documentación

### Actualizar README.md

Si agregas una nueva característica importante, actualiza:

```markdown
## ✨ Características

- Característica nueva: descripción
```

### Comentarios en el Código

```python
# Comentarios para lógica compleja
# Explicación de por qué se hace de esta forma
resultado = algoritmo_especial()

# Comentarios para pasos importantes
# Paso 1: Validar entrada
if not validar(entrada):
    raise ValueError("Entrada inválida")

# Paso 2: Procesar
resultado = procesar(entrada)
```

### Docstrings en Cambios

Siempre documenta lo que hace cada parte:

```python
class NuevaClase:
    """
    Descripción breve.
    
    Descripción más detallada si es necesario.
    Explica el propósito y cuándo usarla.
    
    Attributes:
        atributo1: Descripción
        atributo2: Descripción
    
    Example:
        >>> obj = NuevaClase()
        >>> obj.metodo()
    """
```

---

## Flujo de Desarrollo

### 1. Crear una Rama

```bash
git checkout -b feature/nueva-caracteristica
# o
git checkout -b bugfix/nombre-del-bug
```

### 2. Hacer Cambios

- Modifica los archivos necesarios
- Sigue los estándares de código
- Agrega documentación

### 3. Pruebas

```bash
# Verificar sintaxis
python -m py_compile archivo.py

# Ejecutar pruebas
python -m pytest tests/

# Verificar estilo
flake8 services/ views/ main.py
pylint services/ views/ main.py
```

### 4. Commit y Push

```bash
git add .
git commit -m "Descripción clara del cambio"
git push origin feature/nueva-caracteristica
```

### 5. Pull Request

- Describe qué cambió
- Explica por qué fue necesario
- Referencia issues relacionados

---

## Checklist para Nuevas Características

- ✓ Código sigue PEP 8
- ✓ Funciones tienen docstrings
- ✓ Type hints están incluidos
- ✓ Manejo de errores adecuado
- ✓ Pruebas escritas
- ✓ Documentación actualizada
- ✓ Sin imports circulares
- ✓ Mensajes de error claros

---

## Problemas Comunes

### ImportError: No module named 'services'

```bash
# Asegúrate de estar en el directorio raíz
cd HipergeometricaApp

# Verifica que __init__.py existe
ls services/__init__.py
ls views/__init__.py

# Si no existe, créalos
touch services/__init__.py
touch views/__init__.py
```

### Cambios en requirements.txt

```bash
# Actualizar entorno virtual
pip install -r requirements.txt --upgrade

# Si algo se corrompe
rm -r venv/
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Base de Datos Corrupta

```bash
# Eliminar la BD
rm database/calidad.db

# Se creará automáticamente al ejecutar
python main.py
```

---

## Recursos Útiles

- [PEP 8 - Style Guide for Python](https://pep8.org/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [Flet Documentation](https://flet.dev/)
- [SciPy Documentation](https://docs.scipy.org/)
- [Matplotlib Documentation](https://matplotlib.org/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [ReportLab Documentation](https://www.reportlab.com/docs/reportlab-userguide.pdf)

---

## Contacto y Soporte

Para preguntas sobre desarrollo:
- Revisa la documentación existente
- Consulta los docstrings del código
- Ejecuta EJEMPLOS.py para ver casos de uso

---

**¡Gracias por contribuir!** 🎉

Tus mejoras ayudan a que esta aplicación sea mejor para todos.
