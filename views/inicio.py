"""
Vista Principal - Pantalla de Inicio

Esta es la interfaz gráfica principal donde los usuarios pueden:
- Ingresar los parámetros de la distribución
- Calcular probabilidades
- Generar gráficas y tablas
- Simular inspecciones
- Exportar reportes PDF
"""

import flet as ft
import random
import os
from datetime import datetime
from services.hipergeometrica import DistribucionHipergeometrica
from services.grafica import GeneradorGraficas
from services.pdf import GeneradorPDF
from services.database import GestorBaseDatos


class PantallaInicio:
    """Pantalla principal de la aplicación."""

    def __init__(self, pagina: ft.Page, callback_historial=None):

        self.page = pagina
        self.callback_historial = callback_historial

        # FilePicker
        self.file_picker = ft.FilePicker(
            on_result=self.guardar_pdf_seleccionado
        )

        self.page.overlay.append(self.file_picker)
        self.page.update()
        self.datos_pdf_temp = None

        self.db = GestorBaseDatos("database/calidad.db")
        self.generador_graficas = GeneradorGraficas()
        self.generador_pdf = GeneradorPDF()

        self.distribucion = None
        self.tabla_actual = None
        self.ultima_grafica = None

    def construir_ui(self) -> ft.Container:

        
        """
        Construye y retorna la interfaz de usuario.
        
        Retorna:
            ft.Container: Contenedor principal con toda la interfaz responsiva
        """

        # ==================== INPUTS ====================
        self.input_N = ft.TextField(
            label="Tamaño del Lote (N)",
            hint_text="Ej: 100",
           input_filter=ft.NumbersOnlyInputFilter(),
            width=220,
            dense=True,
            border_radius=10,
            border_color="#2E86AB"
        )

        self.input_K = ft.TextField(
            label="Productos Defectuosos (K)",
            hint_text="Ej: 15",
           input_filter=ft.NumbersOnlyInputFilter(),
            width=220,
            dense=True,
            border_radius=10,
            border_color="#2E86AB"
        )

        self.input_n = ft.TextField(
            label="Tamaño de Muestra (n)",
            hint_text="Ej: 20",
             input_filter=ft.NumbersOnlyInputFilter(),
            width=220,
            dense=True,
            border_radius=10,
            border_color="#2E86AB"
        )

        self.input_x = ft.TextField(
            label="Defectuosos Deseados (x)",
            hint_text="Ej: 3",
            input_filter=ft.NumbersOnlyInputFilter(),
            width=220,
            dense=True,
            border_radius=10,
            border_color="#2E86AB"
        )

        # Contenedor de inputs - Responsive
        inputs_grid = ft.Row(
            controls=[
                ft.Column(controls=[self.input_N, self.input_K], spacing=15),
                ft.Column(controls=[self.input_n, self.input_x], spacing=15)
            ],
            spacing=20,
            alignment=ft.MainAxisAlignment.START,
            wrap=True
        )
        
        container_inputs = ft.Container(
            content=inputs_grid,
            padding=20,
            border_radius=15,
            border=ft.border.all(1, "#2E86AB"),
            bgcolor="#f8f9fa"
        )
        #eleccion para reportes pdf
        self.chk_datos = ft.Checkbox(
            label="Incluir datos de entrada",
            value=True
        )

        self.chk_estadisticas = ft.Checkbox(
            label="Incluir estadísticas",
            value=True
        )

        self.chk_tabla = ft.Checkbox(
            label="Incluir tabla de probabilidades",
            value=True
        )

        self.chk_grafica = ft.Checkbox(
            label="Incluir gráfica",
            value=True
        )

        # ==================== BOTONES - GRID RESPONSIVO ====================
        btn_calcular = ft.ElevatedButton(
            text="🔢 Calcular Probabilidad",
            on_click=self.calcular_probabilidad,
            width=280,
            height=45,
            bgcolor="#2E86AB",
            color="white"
        )

        btn_tabla = ft.ElevatedButton(
            text="📊 Generar Tabla",
            on_click=self.generar_tabla,
            width=280,
            height=45,
            bgcolor="#A23B72",
            color="white"
        )

        btn_grafica = ft.ElevatedButton(
            text="📈 Generar Gráfica",
            on_click=self.generar_grafica,
            width=280,
            height=45,
            bgcolor="#F18F01",
            color="white"
        )

        btn_simular = ft.ElevatedButton(
            text="🎲 Simular Inspección",
            on_click=self.simular_inspeccion,
            width=280,
            height=45,
            bgcolor="#C73E1D",
            color="white"
        )

        btn_pdf = ft.ElevatedButton(
            text="📄 Exportar PDF",
            on_click=self.exportar_pdf,
            width=280,
            height=45,
            bgcolor="#2D6A4F",
            color="white"
        )

        btn_historial = ft.ElevatedButton(
            text="📋 Ver Historial",
            on_click=self.abrir_historial,
            width=280,
            height=45,
            bgcolor="#6A4C93",
            color="white"
        )
        container_pdf = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        "📄 Contenido del Reporte PDF",
                        size=15,
                        weight=ft.FontWeight.BOLD,
                        color="#2D6A4F"
                    ),

                    self.chk_datos,
                    self.chk_estadisticas,
                    self.chk_tabla,
                    self.chk_grafica
                ],
                spacing=5
            ),
            padding=15,
            border_radius=15,
            border=ft.border.all(1, "#2D6A4F"),
            bgcolor="#f1fff5"
        )

        # Contenedor de botones en grid centrado
        container_botones = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[btn_calcular, btn_tabla, btn_grafica],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=15,
                        wrap=True
                    ),
                    ft.Row(
                        controls=[btn_simular, btn_pdf, btn_historial],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=15,
                        wrap=True
                    )
                ],
                spacing=15,
                alignment=ft.MainAxisAlignment.CENTER
            ),
            padding=15
        )

        # ==================== ÁREA DE RESULTADOS ====================
        # Usar TextField multiline para mejor manejo de contenido largo
        self.texto_resultado = ft.TextField(
            value="Los resultados aparecerán aquí",
            multiline=True,
            min_lines=14,
            max_lines=22,
            read_only=True,
            border_color="#2E86AB",
            focused_border_color="#2E86AB"
        )

        container_resultado = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        "Resultados del Análisis",
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color="#2E86AB"
                    ),
                    ft.Divider(height=10, color="#D0D0D0"),
                    self.texto_resultado
                ],
                spacing=10
            ),
            padding=20,
            border_radius=15,
            border=ft.border.all(1, "#2E86AB"),
            bgcolor="#e8f4f8",
            height=400
        )

        # ==================== LAYOUT PRINCIPAL RESPONSIVO ====================
        return ft.Container(
            content=ft.Column(
                controls=[
                    # Encabezado
                    ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Text(
                                    "Control de Calidad en Fábrica",
                                    size=28,
                                  weight=ft.FontWeight.BOLD,
                                    color="#2E86AB"
                                ),
                                ft.Text(
                                    "Análisis de Defectos usando Distribución Hipergeométrica",
                                    size=13,
                                    color="#666"
                                )
                            ],
                            spacing=5
                        ),
                        padding=20,
                        bgcolor="#f8f9fa",
                        border_radius=15
                    ),

                    ft.Divider(height=15, color="#D0D0D0"),

                    # Sección de inputs
                    ft.Text(
                        "📋 Parámetros de la Distribución",
                        size=15,
                        weight=ft.FontWeight.BOLD,
                        color="#2E86AB"
                    ),
                    container_inputs,

                    ft.Divider(height=15, color="#D0D0D0"),

                    # Sección de botones
                    ft.Text(
                        "⚙️ Operaciones",
                        size=15,
                        weight=ft.FontWeight.BOLD,
                        color="#2E86AB"
                    ),
                    container_botones,
                    container_pdf,

                    ft.Divider(height=15, color="#D0D0D0"),

                    # Sección de resultados
                    ft.Text(
                        "📊 Resultados",
                        size=15,
                        weight=ft.FontWeight.BOLD,
                        color="#2E86AB"
                    ),
                    container_resultado
                ],
                scroll=ft.ScrollMode.AUTO,
                spacing=15,
                expand=True
            ),
            padding=20,
            expand=True
        )
    

    def validar_entrada(self) -> bool:
        """
        Valida todos los datos ingresados por el usuario.
        """

        # Campos vacíos
        if not self.input_N.value:
            self.mostrar_alerta("Campo requerido", "Ingrese el tamaño del lote (N).")
            return False

        if not self.input_K.value:
            self.mostrar_alerta("Campo requerido", "Ingrese la cantidad de productos defectuosos (K).")
            return False

        if not self.input_n.value:
            self.mostrar_alerta("Campo requerido", "Ingrese el tamaño de la muestra (n).")
            return False

        if not self.input_x.value:
            self.mostrar_alerta("Campo requerido", "Ingrese la cantidad de defectuosos a analizar (x).")
            return False

        try:
            N = int(self.input_N.value)
            K = int(self.input_K.value)
            n = int(self.input_n.value)
            x = int(self.input_x.value)
        except ValueError:
            self.mostrar_alerta(
                "Error de formato",
                "Todos los valores deben ser números enteros."
            )
            return False

        # Valores positivos
        if N <= 0:
            self.mostrar_alerta(
                "Valor inválido",
                "El tamaño del lote (N) debe ser mayor que cero."
            )
            return False

        if K < 0:
            self.mostrar_alerta(
                "Valor inválido",
                "Los productos defectuosos (K) no pueden ser negativos."
            )
            return False

        if n <= 0:
            self.mostrar_alerta(
                "Valor inválido",
                "El tamaño de la muestra (n) debe ser mayor que cero."
            )
            return False

        if x < 0:
            self.mostrar_alerta(
                "Valor inválido",
                "Los defectuosos a analizar (x) no pueden ser negativos."
            )
            return False

        # Reglas estadísticas
        if K > N:
            self.mostrar_alerta(
                "Datos inconsistentes",
                f"No puede haber {K} defectuosos si el lote solo tiene {N} productos."
            )
            return False

        if n > N:
            self.mostrar_alerta(
                "Muestra inválida",
                f"No puedes extraer una muestra de {n} productos de un lote de {N}."
            )
            return False

        if x > n:
            self.mostrar_alerta(
                "Valor inválido",
                f"No puedes encontrar {x} defectuosos en una muestra de {n} productos."
            )
            return False

        if x > K:
            self.mostrar_alerta(
                "Valor inválido",
                f"No puedes buscar {x} defectuosos si en todo el lote existen solamente {K}."
            )
            return False

        # Casos extremos
        if N > 1000000:
            self.mostrar_alerta(
                "Valor demasiado grande",
                "El tamaño del lote es excesivamente grande para la aplicación."
            )
            return False

        return True

    def calcular_probabilidad(self, e: ft.ControlEvent):
        """
        Calcula todas las probabilidades y las muestra.
        """
        try:
            if not self.validar_entrada():
                return
            print("Validación de entrada exitosa")
            # Obtener valores
            N = int(self.input_N.value)
            K = int(self.input_K.value)
            n = int(self.input_n.value)
            x = int(self.input_x.value)

            # Crear distribución
            self.distribucion = DistribucionHipergeometrica(N, K, n)
            print("Objeto de distribución creado correctamente")
            # Validar parámetros
            if not self.distribucion.validar_parametros():
                self.mostrar_alerta("Error", self.distribucion.obtener_mensaje_error())
                return

            # Calcular probabilidades
            p_exacta = self.distribucion.probabilidad_exacta(x)
            p_menor = self.distribucion.probabilidad_menor(x)
            p_menor_igual = self.distribucion.probabilidad_menor_igual(x)
            p_mayor = self.distribucion.probabilidad_mayor(x)
            p_mayor_igual = self.distribucion.probabilidad_mayor_igual(x)
            media = self.distribucion.calcular_media()
            varianza = self.distribucion.calcular_varianza()
            desv_est = self.distribucion.calcular_desviacion_estandar()

          
            print("Probabilidades calculadas correctamente")
            # Mostrar resultados
            resultado_texto = f"""
╔══════════════════════════════════════════════════════════════╗
║                  ANÁLISIS DE PROBABILIDADES                  ║
╚══════════════════════════════════════════════════════════════╝

📋 PARÁMETROS:
   • Tamaño del lote (N): {N}
   • Productos defectuosos (K): {K}
   • Tamaño de muestra (n): {n}
   • Defectuosos a analizar (x): {x}

📊 PROBABILIDADES:
   • P(X = {x})  = {p_exacta:.6f}
   • P(X < {x})  = {p_menor:.6f}
   • P(X ≤ {x})  = {p_menor_igual:.6f}
   • P(X > {x})  = {p_mayor:.6f}
   • P(X ≥ {x})  = {p_mayor_igual:.6f}

📈 ESTADÍSTICOS:
   • Media (μ): {media:.4f}
   • Varianza (σ²): {varianza:.6f}
   • Desviación Estándar (σ): {desv_est:.6f}

✅ Análisis completado exitosamente
"""
            print("Intentando guardar en BD")
              # Guardar en base de datos
            self.db.guardar_analisis(N, K, n, x, p_exacta, p_menor, p_menor_igual,
                                    p_mayor, p_mayor_igual, media, varianza, desv_est)
            print("Guardado en BD exitoso")
            self.texto_resultado.value = resultado_texto
            self.page.update()

            self.mostrar_alerta("Éxito", "Cálculo realizado correctamente")
            print("Alerta mostrada correctamente")

        except ValueError:
            self.mostrar_alerta("Error", "Por favor ingresa valores numéricos válidos")
        except Exception as ex:
            self.mostrar_alerta("Error", f"Error: {str(ex)}")

    def generar_tabla(self, e: ft.ControlEvent):
        """
        Genera y muestra la tabla de probabilidades.
        """
        try:
            if not self.validar_entrada():
                return

            N = int(self.input_N.value)
            K = int(self.input_K.value)
            n = int(self.input_n.value)

            self.distribucion = DistribucionHipergeometrica(N, K, n)

            if not self.distribucion.validar_parametros():
                self.mostrar_alerta("Error", self.distribucion.obtener_mensaje_error())
                return

            self.tabla_actual = self.distribucion.generar_tabla_probabilidades()

            # Construir texto de tabla
            tabla_texto = "x  │  P(X=x)      │  P(X≤x)      │  P(X≥x)\n"
            tabla_texto += "─" * 55 + "\n"

            for fila in self.tabla_actual:
                x = fila['x']
                p_exacta = fila['P(X=x)']
                p_menor_igual = fila['P(X<=x)']
                p_mayor_igual = fila['P(X>=x)']
                tabla_texto += f"{x:<3}│  {p_exacta:>10.6f}  │  {p_menor_igual:>10.6f}  │  {p_mayor_igual:>10.6f}\n"

            resultado_texto = f"""
╔══════════════════════════════════════════════════════════════╗
║              TABLA DE PROBABILIDADES                          ║
╚══════════════════════════════════════════════════════════════╝

Parámetros: N={N}, K={K}, n={n}

{tabla_texto}
"""
            self.texto_resultado.value = resultado_texto
            self.page.update()
            self.mostrar_alerta("Éxito", "Tabla generada correctamente")

        except ValueError:
            self.mostrar_alerta("Error", "Por favor ingresa valores numéricos válidos")
        except Exception as ex:
            self.mostrar_alerta("Error", f"Error: {str(ex)}")

    def generar_grafica(self, e: ft.ControlEvent):
        """
        Genera una gráfica de la distribución.
        """
        try:
            if not self.validar_entrada():
                return

            N = int(self.input_N.value)
            K = int(self.input_K.value)
            n = int(self.input_n.value)

            self.distribucion = DistribucionHipergeometrica(N, K, n)

            if not self.distribucion.validar_parametros():
                self.mostrar_alerta("Error", self.distribucion.obtener_mensaje_error())
                return

            # Obtener datos para gráfica
            x_valores, probabilidades = self.distribucion.obtener_datos_grafica()

            # Generar gráfica
            titulo = f"Distribución Hipergeométrica (N={N}, K={K}, n={n})"
            fig = self.generador_graficas.generar_distribucion(
                x_valores, probabilidades, titulo,
                "reports/grafica_distribucion.png"
            )

            self.ultima_grafica = "reports/grafica_distribucion.png"

            resultado_texto = f"""
╔══════════════════════════════════════════════════════════════╗
║                    GRÁFICA GENERADA                          ║
╚══════════════════════════════════════════════════════════════╝

✅ Gráfica creada exitosamente
📁 Guardada en: {self.ultima_grafica}

Parámetros:
   • Tamaño del lote (N): {N}
   • Productos defectuosos (K): {K}
   • Tamaño de muestra (n): {n}
"""
            self.texto_resultado.value = resultado_texto
            self.generador_graficas.cerrar_figura(fig)
            self.page.update()
            self.mostrar_alerta("Éxito", "Gráfica generada en reports/grafica_distribucion.png")

        except ValueError:
            self.mostrar_alerta("Error", "Por favor ingresa valores numéricos válidos")
        except Exception as ex:
            self.mostrar_alerta("Error", f"Error: {str(ex)}")

    def simular_inspeccion(self, e: ft.ControlEvent):
        """
        Simula una inspección aleatoria de la muestra.
        """
        try:
            if not self.validar_entrada():
                return

            N = int(self.input_N.value)
            K = int(self.input_K.value)
            n = int(self.input_n.value)
            x = int(self.input_x.value)

            self.distribucion = DistribucionHipergeometrica(N, K, n)

            if not self.distribucion.validar_parametros():
                self.mostrar_alerta("Error", self.distribucion.obtener_mensaje_error())
                return

            # Simular extracción de muestra
            # Crear lista con todos los elementos
            lote = ['defectuosos' if i < K else 'bueno' for i in range(N)]
            muestra = random.sample(lote, n)
            defectuosos_encontrados = muestra.count('defectuosos')

            # Calcular probabilidad teórica
            p_teorica = self.distribucion.probabilidad_exacta(defectuosos_encontrados)

            # Guardar en BD
            self.db.guardar_simulacion(N, K, n, defectuosos_encontrados, p_teorica)

            resultado_texto = f"""
╔══════════════════════════════════════════════════════════════╗
║                SIMULACIÓN DE INSPECCIÓN                      ║
╚══════════════════════════════════════════════════════════════╝

📦 LOTE INICIAL:
   • Total de productos: {N}
   • Productos defectuosos: {K}
   • Tasa de defectuosidad: {K/N*100:.2f}%

🔍 MUESTRA SELECCIONADA:
   • Tamaño de muestra: {n}
   • Defectuosos encontrados: {defectuosos_encontrados}
   • Tasa de defectuosidad en muestra: {defectuosos_encontrados/n*100:.2f}%

📊 ANÁLISIS:
   • Probabilidad teórica P(X={defectuosos_encontrados}): {p_teorica:.6f}

✅ Simulación completada exitosamente
"""
            self.texto_resultado.value = resultado_texto
            self.page.update()
            self.mostrar_alerta("Éxito", f"Se encontraron {defectuosos_encontrados} defectuosos")

        except ValueError:
            self.mostrar_alerta("Error", "Por favor ingresa valores numéricos válidos")
        except Exception as ex:
            self.mostrar_alerta("Error", f"Error: {str(ex)}")

    def exportar_pdf(self, e: ft.ControlEvent):
        """
        Exporta un reporte PDF con los análisis actuales.
        Permite al usuario seleccionar la ubicación para guardar.
        """
        try:
            if not self.distribucion:
                self.mostrar_alerta("Error", "Por favor realiza un cálculo primero")
                return

            # Preparar datos para PDF
            N = int(self.input_N.value)
            K = int(self.input_K.value)
            n = int(self.input_n.value)
            x = int(self.input_x.value)

         

            distribucion = self.distribucion
            datos_pdf = {
                'N': N,
                'K': K,
                'n': n,
                'x': x,
                'probabilidad_exacta': distribucion.probabilidad_exacta(x),
                'probabilidad_menor': distribucion.probabilidad_menor(x),
                'probabilidad_menor_igual': distribucion.probabilidad_menor_igual(x),
                'probabilidad_mayor': distribucion.probabilidad_mayor(x),
                'probabilidad_mayor_igual': distribucion.probabilidad_mayor_igual(x),
                'media': distribucion.calcular_media(),
                'varianza': distribucion.calcular_varianza(),
                'desviacion_estandar': distribucion.calcular_desviacion_estandar()
            }
            opciones_pdf = {
                "datos": self.chk_datos.value,
                "estadisticas": self.chk_estadisticas.value,
                "tabla": self.chk_tabla.value,
                "grafica": self.chk_grafica.value
            }
            # Guardar datos temporalmente
            self.datos_pdf_temp = {
                "datos_pdf": datos_pdf,
                "tabla": self.tabla_actual or [],
                "grafica": self.ultima_grafica,
                "opciones": opciones_pdf
            }

            # Abrir diálogo para elegir ubicación
            # El usuario puede seleccionar cualquier carpeta y especificar el nombre
            nombre_archivo = f"reporte_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            
            # Directorio inicial sugerido (Documentos del usuario)
            directorio_inicial = os.path.expanduser("~/Documents")
            if not os.path.exists(directorio_inicial):
                directorio_inicial = os.path.expanduser("~")
            
            self.file_picker.save_file(
                dialog_title="Guardar Reporte PDF - Selecciona la ubicación",
                file_name=nombre_archivo,
                initial_directory=directorio_inicial,
                allowed_extensions=["pdf"]
            )

            return
          
        except Exception as ex:
            self.mostrar_alerta("Error", f"Error: {str(ex)}")


    def guardar_pdf_seleccionado(self, e: ft.FilePickerResultEvent):
        """
        Guarda el PDF en la ruta seleccionada por el usuario.
        Valida y asegura que la ruta tenga la extensión correcta.
        """
        try:
            if not e.path:
                return

            # Obtener la ruta seleccionada
            ruta_seleccionada = e.path
            
            # Asegurar que tenga la extensión .pdf
            if not ruta_seleccionada.lower().endswith('.pdf'):
                ruta_seleccionada += '.pdf'

            # Generar el reporte en la ubicación seleccionada
            exito = self.generador_pdf.generar_reporte_analisis(
                self.datos_pdf_temp["datos_pdf"],
                self.datos_pdf_temp["tabla"],
                self.datos_pdf_temp["grafica"],
                ruta_seleccionada,
                self.datos_pdf_temp["opciones"]
            )

            if exito:
                # Mensaje de éxito
                self.mostrar_alerta(
                    "✅ Éxito",
                    f"Reporte PDF guardado correctamente\n\n📁 Ubicación:\n{ruta_seleccionada}"
                )

                # Agregar información al área de resultados
                self.texto_resultado.value += (
                    f"\n\n✅ PDF guardado en:\n{ruta_seleccionada}"
                )

              

                self.page.update()

            else:
                self.mostrar_alerta(
                    "❌ Error",
                    "No se pudo generar el PDF. Verifica que la ubicación sea accesible."
                )

        except Exception as ex:
            self.mostrar_alerta(
                "❌ Error",
                f"Error al guardar PDF: {str(ex)}"
            )

    def abrir_historial(self, e: ft.ControlEvent):
        """
        Abre la pantalla de historial.
        """
        try:
            if self.callback_historial:
                self.callback_historial()
        except Exception as ex:
            self.mostrar_alerta("Error", f"Error: {str(ex)}")

 

    def mostrar_alerta(self, titulo: str, mensaje: str):

        dlg = ft.AlertDialog(
            modal=True,
            title=ft.Text(titulo),
            content=ft.Text(mensaje),
            actions=[
                ft.TextButton(
                    "OK",
                    on_click=lambda e: self.cerrar_dialogo(dlg)
                )
            ]
        )
        self.page.open(dlg)
        self.page.dialog = dlg
        dlg.open = True
        self.page.update()

    def cerrar_dialogo(self, dlg):
        self.page.close(dlg)
