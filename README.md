# 📊 Sistema de Control de Calidad en Fábrica

## Descripción

Aplicación de escritorio profesional desarrollada en Python con **Flet** que implementa la **Distribución Hipergeométrica** para analizar y controlar la calidad de lotes de producción en fábricas.

La aplicación permite calcular probabilidades de defectos en muestras, generar gráficas, simular inspecciones y exportar reportes en PDF.

## ✨ Características

### Cálculos Estadísticos
- **Probabilidad Exacta**: P(X = x)
- **Probabilidad Acumulada Menor**: P(X < x)
- **Probabilidad Acumulada Menor o Igual**: P(X ≤ x)
- **Probabilidad Acumulada Mayor**: P(X > x)
- **Probabilidad Acumulada Mayor o Igual**: P(X ≥ x)
- **Estadísticos**: Media (μ), Varianza (σ²), Desviación Estándar (σ)

### Funcionalidades
- 🔢 **Calcular Probabilidades**: Análisis completo de la distribución hipergeométrica
- 📊 **Generar Tablas**: Tabla detallada con todos los posibles valores
- 📈 **Generar Gráficas**: Visualización de la distribución
- 🎲 **Simular Inspección**: Simulación de muestreo sin reemplazo
- 📄 **Exportar PDF**: Reportes profesionales con todos los datos
- 📋 **Historial**: Consulta de análisis anteriores guardados en BD

### Interfaz
- Diseño moderno y profesional con Flet
- Validación de entradas
- Manejo robusto de errores
- Interfaz intuitiva y fácil de usar
- Tarjetas informativas con resultados

## 🛠️ Tecnologías Utilizadas

| Tecnología | Propósito |
|-----------|----------|
| **Flet** | Framework GUI multiplataforma |
| **SciPy** | Cálculos de distribución hipergeométrica |
| **NumPy** | Operaciones numéricas |
| **Matplotlib** | Generación de gráficas |
| **ReportLab** | Generación de reportes PDF |
| **SQLite** | Base de datos para historial |
| **Python 3.8+** | Lenguaje de programación |

## 📁 Estructura del Proyecto

```
HipergeometricaApp/
├── main.py                      # Archivo principal de la aplicación
├── requirements.txt             # Dependencias del proyecto
├── README.md                    # Este archivo
│
├── views/                       # Interfaz gráfica
│   ├── inicio.py               # Pantalla principal
│   └── historial.py            # Pantalla de historial
│
├── services/                    # Lógica de negocio
│   ├── hipergeometrica.py      # Cálculos estadísticos
│   ├── database.py             # Gestión de SQLite
│   ├── grafica.py              # Generación de gráficas
│   └── pdf.py                  # Generación de PDFs
│
├── database/                    # Base de datos
│   └── calidad.db              # Archivo de SQLite (se crea automáticamente)
│
├── reports/                     # Reportes generados
│   ├── *.pdf                   # Reportes PDF
│   └── *.png                   # Gráficas en PNG
│
└── assets/                      # Recursos (imágenes, etc.)
```

## 📋 Requisitos Previos

- **Python 3.8 o superior**
- **pip** (gestor de paquetes de Python)
- Conexión a internet (para descargar paquetes)

## 🚀 Instalación

### 1. Clonar o descargar el proyecto

```bash
cd HipergeometricaApp
```

### 2. Crear un entorno virtual (recomendado)

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**En macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 🎯 Cómo Usar la Aplicación

### Ejecutar la aplicación

```bash
python main.py
```

La aplicación se abrirá en una ventana de escritorio.

### Flujo de Uso

#### 1. **Ingresar Parámetros**

En la pantalla principal, ingresa los siguientes datos:

- **Tamaño del Lote (N)**: Cantidad total de productos en el lote
- **Productos Defectuosos (K)**: Cantidad de productos defectuosos conocidos en el lote
- **Tamaño de Muestra (n)**: Cantidad de productos a inspeccionar (muestreo sin reemplazo)
- **Defectuosos Deseados (x)**: Cantidad de defectuosos que quieres analizar

**Ejemplo:**
- N = 100 (lote de 100 productos)
- K = 15 (hay 15 defectuosos)
- n = 20 (se inspecciona una muestra de 20)
- x = 3 (se quiere saber la probabilidad de encontrar 3 defectuosos)

#### 2. **Calcular Probabilidad**

Haz clic en el botón **🔢 Calcular Probabilidad**.

La aplicación mostrará:
- P(X = 3): Probabilidad exacta de encontrar 3 defectuosos
- P(X < 3), P(X ≤ 3), P(X > 3), P(X ≥ 3): Probabilidades acumuladas
- Media (μ), Varianza (σ²), Desviación Estándar (σ)

#### 3. **Generar Tabla**

Haz clic en **📊 Generar Tabla** para ver una tabla con todos los posibles valores de x y sus probabilidades correspondientes.

#### 4. **Generar Gráfica**

Haz clic en **📈 Generar Gráfica** para visualizar la distribución en forma de gráfico de barras.

#### 5. **Simular Inspección**

Haz clic en **🎲 Simular Inspección** para simular una inspección aleatoria del lote y comparar resultados teóricos con los encontrados.

#### 6. **Exportar Reportes**

- **📄 Exportar PDF**: Genera un reporte profesional con todos los datos, cálculos, tabla y gráficas (guardado en `reports/`)

#### 7. **Consultar Historial**

Haz clic en **📋 Ver Historial** para ver todos los análisis y simulaciones previas guardadas en la base de datos.

## 📐 Fórmula Matemática

La **Distribución Hipergeométrica** calcula la probabilidad de encontrar exactamente x elementos de un tipo en una muestra de n elementos, sin reemplazo, de una población de N elementos que contiene K elementos de ese tipo.

### Fórmula:

```
P(X = x) = [C(K,x) × C(N-K,n-x)] / C(N,n)
```

Donde:
- **N**: Tamaño total de la población
- **K**: Cantidad de elementos de interés (defectuosos)
- **n**: Tamaño de la muestra
- **x**: Cantidad de elementos de interés en la muestra
- **C(n,k)**: Combinaciones (n!/k!(n-k)!)

### Estadísticos:

- **Media**: μ = n × (K/N)
- **Varianza**: σ² = n × (K/N) × (1 - K/N) × ((N-n)/(N-1))
- **Desviación Estándar**: σ = √σ²

## 🔐 Seguridad y Validación

La aplicación incluye:

✅ **Validación de Entrada**
- Verifica que todos los campos estén completos
- Valida que los valores sean numéricos
- Verifica que los parámetros sean válidos para la distribución

✅ **Manejo de Errores**
- Mensajes de error descriptivos
- Gestión de excepciones
- Prevención de divisiones por cero

✅ **Base de Datos Segura**
- Uso de SQLite con prepared statements
- Protección contra inyecciones SQL
- Transacciones seguras

## 📊 Ejemplos de Uso

### Ejemplo 1: Control de Calidad Simple

```
Un fabricante produce lotes de 500 unidades.
Históricamente, el 5% están defectuosas (25 unidades).
Se inspecciona una muestra de 50 unidades.

Preguntas:
- ¿Cuál es la probabilidad de encontrar exactamente 2 defectuosos?
- ¿Cuál es la probabilidad de encontrar 2 o menos defectuosos?

Parámetros:
- N = 500
- K = 25
- n = 50
- x = 2

Resultado: Se obtienen las probabilidades y se puede tomar una decisión
sobre la calidad del lote.
```

### Ejemplo 2: Análisis Comparativo

```
Se quiere comparar dos métodos de producción.
Método A: 1000 unidades, 50 defectuosas
Método B: 1000 unidades, 30 defectuosas

Se inspecciona una muestra de 100 de cada método.

La aplicación permite:
- Calcular la distribución para cada método
- Generar gráficas comparativas
- Determinar cuál método es más confiable
```

## 📄 Exportación de Reportes

### Reporte PDF Incluye:

1. **Información General**
   - Fecha y hora de generación
   - Parámetros ingresados

2. **Tabla de Probabilidades**
   - Todos los posibles valores de x
   - P(X=x), P(X≤x), P(X≥x)

3. **Estadísticos**
   - Media, Varianza, Desviación Estándar

4. **Gráfica**
   - Visualización de la distribución

5. **Formato Profesional**
   - Diseño limpio y moderno
   - Fácil de presentar

## 🐛 Solución de Problemas

### Error: "ModuleNotFoundError"

```bash
# Asegúrate de tener activado el entorno virtual
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Instala las dependencias nuevamente
pip install -r requirements.txt
```

### Error: "Port already in use"

```bash
# Flet usa un puerto local. Si hay conflicto:
# Reinicia la aplicación o usa:
python main.py
```

### Base de Datos Corrupta

```bash
# Elimina el archivo de BD
rm database/calidad.db

# La aplicación creará una nueva automáticamente
python main.py
```

## 📚 Documentación del Código

Cada módulo está completamente documentado con:

- **Docstrings**: Explicación de cada función
- **Comentarios**: Explicación de lógica compleja
- **Type Hints**: Indicación de tipos de datos
- **Ejemplos**: Casos de uso

### Ejemplo de Docstring:

```python
def probabilidad_exacta(self, x: int) -> float:
    """
    Calcula P(X = x): Probabilidad de encontrar exactamente x defectuosos.

    P(X=x) = [C(K,x) × C(N-K,n-x)] / C(N,n)

    Args:
        x (int): Cantidad de defectuosos buscados

    Returns:
        float: Probabilidad exacta
    """
```

## 🔄 Flujo de Datos

```
┌─────────────────────┐
│  ENTRADA DEL USUARIO│
│  (N, K, n, x)      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────────────────┐
│ VALIDACIÓN DE PARÁMETROS        │
│ (Verificar valores válidos)     │
└──────────┬──────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│ CÁLCULO (scipy.stats.hypergeom) │
│ Probabilidades y estadísticos   │
└──────────┬──────────────────────┘
           │
           ├─────────────────────────────┐
           │                             │
           ▼                             ▼
    ┌────────────────┐         ┌─────────────────┐
    │ GUARDAR EN BD  │         │ MOSTRAR EN GUI  │
    │ (SQLite)       │         │ (Flet)          │
    └────────────────┘         └────────┬────────┘
                                        │
                                        ├──────┬──────┬─────────┐
                                        │      │      │         │
                                        ▼      ▼      ▼         ▼
                                     TABLA GRÁFICA PDF HISTORIAL
```

## 🎓 Propósito Educativo

Esta aplicación es ideal para:

- 📚 Proyectos universitarios de estadística
- 🏭 Control de calidad en manufactura
- 📊 Análisis de datos en python
- 🎯 Demostración de distribuciones estadísticas
- 💼 Presentaciones profesionales

## 📝 Notas Importantes

1. **Muestreo sin Reemplazo**: La aplicación implementa correctamente el muestreo sin reemplazo (hipergeométrico)

2. **Precisión**: Utiliza SciPy que tiene algoritmos optimizados para precisión numérica

3. **Límites**: Para poblaciones muy grandes (N > 100,000), considera usar la aproximación normal

4. **Reportes**: Los PDFs se guardan en `reports/` con timestamp

5. **Historial**: Todos los análisis se guardan automáticamente en la BD

## 🤝 Contribuciones

Si encuentras errores o tienes sugerencias, por favor reporta.

## 📄 Licencia

Este proyecto es de código abierto para fines educativos.

## 👨‍💻 Información del Desarrollo

- **Versión**: 1.0
- **Estado**: Completo y funcional
- **Python**: 3.8+
- **Plataformas**: Windows, macOS, Linux

---

**¡Gracias por usar el Sistema de Control de Calidad en Fábrica!** 🎉

Para preguntas o soporte, consulta la documentación del código en los archivos .py
