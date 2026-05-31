# 🚀 Guía Rápida de Inicio

## Inicio Rápido en 3 Pasos

### 1. Instalar Dependencias
```bash
pip install -r requirements.txt
```

### 2. Ejecutar la Aplicación
```bash
python main.py
```

### 3. ¡Usar la Aplicación!
- Ingresa los parámetros (N, K, n, x)
- Haz clic en "Calcular Probabilidad"
- Explora todas las funciones

---

## 📊 Ejemplo Práctico Paso a Paso

### Escenario
Una fábrica tiene:
- **Lote de 100 productos**
- **15 productos defectuosos**
- Se inspecciona una muestra de **20 productos**
- Se quiere saber la probabilidad de encontrar **3 defectuosos**

### Pasos

1. **Abre la aplicación**
   ```bash
   python main.py
   ```

2. **Ingresa los valores**
   - Tamaño del Lote (N): `100`
   - Productos Defectuosos (K): `15`
   - Tamaño de Muestra (n): `20`
   - Defectuosos Deseados (x): `3`

3. **Haz clic en "Calcular Probabilidad"**
   - Verás: P(X=3) ≈ 0.226
   - Esto significa hay un 22.6% de probabilidad de encontrar exactamente 3 defectuosos

4. **Explora otros botones**
   - 📊 "Generar Tabla": Ve todas las probabilidades posibles
   - 📈 "Generar Gráfica": Visualiza la distribución
   - 🎲 "Simular Inspección": Simula una inspección real
   - 📄 "Exportar PDF": Genera un reporte

---

## 📚 Arquitectura del Código

```
main.py (Entrada Principal)
  │
  ├── views/
  │   ├── inicio.py (Interfaz Principal)
  │   └── historial.py (Gestión de Historial)
  │
  └── services/
      ├── hipergeometrica.py (Cálculos Matemáticos)
      ├── database.py (Gestión de Base de Datos)
      ├── grafica.py (Generación de Gráficas)
      └── pdf.py (Generación de Reportes)
```

---

## 🔧 Módulos Principales

### 1. `hipergeometrica.py`
**Propósito**: Realizar todos los cálculos estadísticos

```python
from services.hipergeometrica import DistribucionHipergeometrica

# Crear una distribución
dist = DistribucionHipergeometrica(N=100, K=15, n=20)

# Calcular probabilidades
p_exacta = dist.probabilidad_exacta(3)  # P(X=3)
media = dist.calcular_media()  # Esperanza
varianza = dist.calcular_varianza()  # Varianza

# Generar tabla
tabla = dist.generar_tabla_probabilidades()
```

### 2. `database.py`
**Propósito**: Guardar y recuperar análisis

```python
from services.database import GestorBaseDatos

# Crear gestor
db = GestorBaseDatos("database/calidad.db")

# Guardar un análisis
analisis_id = db.guardar_analisis(
    N=100, K=15, n=20, x=3,
    p_exacta=0.226, p_menor=0.5, ...
)

# Recuperar historial
historial = db.obtener_analisis(limite=50)
```

### 3. `grafica.py`
**Propósito**: Crear visualizaciones

```python
from services.grafica import GeneradorGraficas

# Crear generador
gen = GeneradorGraficas()

# Generar gráfica
fig = gen.generar_distribucion(
    x_valores=[0, 1, 2, 3, 4],
    probabilidades=[0.1, 0.2, 0.3, 0.2, 0.2],
    titulo="Mi Distribución",
    guardar_ruta="reports/grafica.png"
)
```

### 4. `pdf.py`
**Propósito**: Generar reportes PDF

```python
from services.pdf import GeneradorPDF

# Crear generador
gen_pdf = GeneradorPDF()

# Generar reporte
exito = gen_pdf.generar_reporte_analisis(
    datos_analisis={...},
    tabla_probabilidades=[...],
    ruta_grafica="reports/grafica.png",
    ruta_salida="reports/reporte.pdf"
)
```

---

## 🎨 Interfaz Gráfica (Flet)

### Pantalla Principal (`inicio.py`)

**Elementos**:
- 📝 Campos de entrada para N, K, n, x
- 🔢 Botón Calcular Probabilidad
- 📊 Botón Generar Tabla
- 📈 Botón Generar Gráfica
- 🎲 Botón Simular Inspección
- 📄 Botón Exportar PDF
- 📋 Botón Ver Historial
- 📱 Área de resultados

### Pantalla de Historial (`historial.py`)

**Funcionalidades**:
- Ver todos los análisis anteriores
- Ver todas las simulaciones
- Eliminar registros individuales
- Limpiar todo el historial

---

## 💾 Base de Datos

SQLite almacena dos tablas:

### Tabla: `analisis`
| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | INTEGER | Identificador único |
| fecha | TIMESTAMP | Fecha/hora del análisis |
| N | INTEGER | Tamaño de la población |
| K | INTEGER | Defectuosos en la población |
| n | INTEGER | Tamaño de la muestra |
| x | INTEGER | Defectuosos analizados |
| probabilidad_exacta | REAL | P(X=x) |
| media | REAL | Media de la distribución |
| varianza | REAL | Varianza |
| desviacion_estandar | REAL | Desviación estándar |

### Tabla: `simulaciones`
| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | INTEGER | Identificador único |
| fecha | TIMESTAMP | Fecha/hora de la simulación |
| N | INTEGER | Tamaño del lote |
| K | INTEGER | Defectuosos en el lote |
| n | INTEGER | Tamaño de muestra |
| defectuosos_encontrados | INTEGER | Resultado de la simulación |
| probabilidad_teorica | REAL | Probabilidad teórica |

---

## 📈 Fórmulas Implementadas

### Distribución Hipergeométrica
```
P(X = x) = [C(K,x) × C(N-K,n-x)] / C(N,n)
```

### Media
```
μ = n × (K/N)
```

### Varianza
```
σ² = n × (K/N) × (1-K/N) × ((N-n)/(N-1))
```

### Desviación Estándar
```
σ = √σ²
```

---

## 🐛 Solución de Problemas Comunes

### "Import Error: No module named 'flet'"
```bash
# Solución: Instalar dependencias
pip install -r requirements.txt
```

### "Database is locked"
```bash
# Solución: Cierra todas las instancias de la aplicación
# La BD se abrirá correctamente
```

### "Matplotlib backend error"
```bash
# Esto no debería ocurrir, pero si sucede:
# En grafica.py usamos backend 'Agg' que no requiere pantalla
```

---

## 🔒 Validaciones Implementadas

✅ **Parámetros válidos**
- N > 0
- K ≥ 0
- n > 0
- K ≤ N
- n ≤ N
- x es coherente con N, K, n

✅ **Entrada del usuario**
- Campos no vacíos
- Valores numéricos
- Sin inyección SQL en BD

✅ **Cálculos numéricos**
- Manejo de divisiones por cero
- Limites en probabilidades (0-1)
- Precisión en aritmética

---

## 📊 Casos de Uso Reales

### Caso 1: Control de Calidad en Manufactura
```
Problema: Un lote de 500 productos tiene 25 defectuosos
Acción: Inspeccionar 100 productos
Pregunta: ¿Cuál es la probabilidad de encontrar ≤ 5 defectuosos?

N = 500, K = 25, n = 100, x = 5
P(X ≤ 5) ≈ 0.73 → 73% de probabilidad
```

### Caso 2: Control de Importaciones
```
Problema: Se reciben 1000 productos, se sabe que 50 son defectuosos
Acción: Inspeccionar una muestra de 50
Pregunta: ¿Cuál es la probabilidad de encontrar 3 o más defectuosos?

N = 1000, K = 50, n = 50, x = 3
P(X ≥ 3) ≈ 0.42 → 42% de probabilidad
```

---

## 🎓 Aprendizaje

Esta aplicación enseña:
- 📊 Distribuciones estadísticas
- 💻 Desarrollo GUI en Python
- 🗄️ Gestión de bases de datos
- 📈 Visualización de datos
- 📄 Generación de reportes
- 🏗️ Arquitectura de software

---

## 📞 Soporte

- Revisa el archivo `README.md` para documentación completa
- Consulta los docstrings en el código (comienzan con `"""`)
- Verifica los comentarios en las funciones complejas

---

**¡Listo para comenzar! 🎉**

Ejecuta `python main.py` y disfruta de la aplicación.
