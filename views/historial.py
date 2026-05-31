"""
Vista de Historial

Permite consultar y administrar el historial de análisis
guardados en la base de datos SQLite.

Compatible con Flet 0.28.3
"""

import flet as ft
from services.database import GestorBaseDatos


class PantallaHistorial:
    """
    Componente que muestra el historial de análisis y simulaciones.
    Compatible con Flet 0.28.3 (interfaz gráfica simplificada)
    """

    def __init__(self, pagina: ft.Page, en_cerrar_callback=None):
        """
        Inicializa la pantalla de historial.

        Args:
            pagina (ft.Page): Página de Flet
            en_cerrar_callback: Función a ejecutar al cerrar
        """
        self.page = pagina
        self.db = GestorBaseDatos("database/calidad.db")
        self.en_cerrar_callback = en_cerrar_callback
        self.tab_seleccionado = 0  # 0: análisis, 1: simulaciones
        
        # Contenedores para los datos - Con altura mínima y scroll adecuado
        self.contenedor_analisis = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            expand=True
        )
        self.contenedor_simulaciones = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            expand=True
        )

    def construir_ui(self) -> ft.Container:

        # ==================== ENCABEZADO CON BOTÓN VOLVER ====================

        header = ft.Row(
        controls=[
            ft.IconButton(
                icon=ft.Icons.ARROW_BACK,
                tooltip="Volver al menú principal",
                on_click=self.cerrar_ventana,
                icon_color="#2E86AB"
            ),
            ft.Text(
                "Historial de Análisis y Simulaciones",
                size=24,
                weight=ft.FontWeight.BOLD,
                color="#2E86AB"
            )
        ],
        spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.CENTER
         )
        """
        Construye y retorna la interfaz del historial.

        Returns:
            ft.Container: Contenedor principal responsivo
        """

        # ==================== ENCABEZADO ====================
        titulo = ft.Text(
            "Historial de Análisis y Simulaciones",
            size=24,
           weight=ft.FontWeight.BOLD,
            color="#2E86AB"
        )

        # ==================== TABS RESPONSIVOS ====================
        tabs = ft.Tabs(
               selected_index=0,
    expand=1,
    on_change=self.cambiar_tab,

            tabs=[
                ft.Tab(
                    text="📊 Análisis",
                    content=self.contenedor_analisis
                ),
                ft.Tab(
                    text="🎲 Simulaciones",
                    content=self.contenedor_simulaciones
                )
            ]
        )

        # ==================== BOTONES ====================
        btn_actualizar = ft.ElevatedButton(
            text="🔄 Actualizar",
            on_click=self.actualizar_datos,
            bgcolor="#2E86AB",
            color="white"
        )

        btn_limpiar = ft.ElevatedButton(
            text="🗑️ Limpiar Todo",
            on_click=self.limpiar_historial,
            bgcolor="#C73E1D",
            color="white"
        )

        

        container_botones = ft.Row(
            controls=[btn_actualizar, btn_limpiar],
            spacing=15,
            alignment=ft.MainAxisAlignment.CENTER,
            wrap=True
        )

        # ==================== CARGAR DATOS INICIALES ====================
        self.actualizar_datos(None)

        # ==================== ENSAMBLAJE RESPONSIVO ====================
        return ft.Container(
            content=ft.Column(
                controls=[
                    # Encabezado
                    ft.Container(
                        content=header,
                        padding=20,
                        bgcolor="#f8f9fa",
                        border_radius=15
                    ),
                    
                    ft.Divider(height=15, color="#D0D0D0"),
                    
                    # Tabs con contenido (ocupa espacio disponible)
                    tabs,
                    
                    ft.Divider(height=15, color="#D0D0D0"),
                    
                    # Botones de acción
                    container_botones,
                    
                    ft.Container(height=10)
                ],
                scroll=ft.ScrollMode.AUTO,
                spacing=10,
                expand=True
            ),
            padding=20,
            expand=True
        )

    def cambiar_tab(self, e: ft.ControlEvent):
        """
        Maneja el cambio entre tabs.
        """
        self.tab_seleccionado = e.control.selected_index
        self.actualizar_datos(None)

    def actualizar_datos(self, e: ft.ControlEvent):
        """
        Actualiza los datos mostrados en los tabs.
        """
        try:
            if self.tab_seleccionado == 0:
                self.mostrar_analisis()
            else:
                self.mostrar_simulaciones()
        except Exception as ex:
            self.mostrar_error(f"Error al actualizar: {str(ex)}")

    def mostrar_analisis(self):
        """
        Muestra el historial de análisis.
        """
        try:
            self.contenedor_analisis.controls.clear()

            analisis_list = self.db.obtener_analisis(50)

            if not analisis_list:
                self.contenedor_analisis.controls.append(
                    ft.Text("No hay análisis guardados", size=14, color="#999")
                )
                self.page.update()
                return

            # Crear tarjetas para cada análisis
            for analisis in analisis_list:
                tarjeta = self._crear_tarjeta_analisis(analisis)
                self.contenedor_analisis.controls.append(tarjeta)

            self.page.update()

        except Exception as ex:
            self.mostrar_error(f"Error: {str(ex)}")

    def mostrar_simulaciones(self):
        """
        Muestra el historial de simulaciones.
        """
        try:
            self.contenedor_simulaciones.controls.clear()

            simulaciones_list = self.db.obtener_simulaciones(50)

            if not simulaciones_list:
                self.contenedor_simulaciones.controls.append(
                    ft.Text("No hay simulaciones guardadas", size=14, color="#999")
                )
                self.page.update()
                return

            # Crear tarjetas para cada simulación
            for simulacion in simulaciones_list:
                tarjeta = self._crear_tarjeta_simulacion(simulacion)
                self.contenedor_simulaciones.controls.append(tarjeta)

            self.page.update()

        except Exception as ex:
            self.mostrar_error(f"Error: {str(ex)}")

    def _crear_tarjeta_analisis(self, analisis: dict) -> ft.Container:
        """
        Crea una tarjeta con los datos de un análisis.

        Args:
            analisis (dict): Datos del análisis

        Returns:
            ft.Container: Tarjeta formateada
        """
        fecha = str(analisis['fecha']).split('.')[0]  # Quitar milisegundos

        contenido = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(f"ID: {analisis['id']}", size=12, weight=ft.FontWeight.BOLD, color="#2E86AB"),
                        ft.Text(f"{fecha}", size=11, color="#999")
                    ],
                    spacing=20
                ),
                ft.Row(
                    controls=[
                        ft.Column(
                            controls=[
                                ft.Text("Parámetros:", size=11, weight=ft.FontWeight.BOLD),
                                ft.Text(f"N (lote): {analisis['N']}", size=10),
                                ft.Text(f"K (defectuosos): {analisis['K']}", size=10),
                                ft.Text(f"n (muestra): {analisis['n']}", size=10),
                                ft.Text(f"x (buscados): {analisis['x']}", size=10),
                            ],
                            spacing=2,
                            expand=True
                        ),
                        ft.Column(
                            controls=[
                                ft.Text("Probabilidades:", size=11, weight=ft.FontWeight.BOLD),
                                ft.Text(f"P(X=x): {analisis['probabilidad_exacta']:.6f}", size=10),
                                ft.Text(f"P(X≤x): {analisis['probabilidad_menor_igual']:.6f}", size=10),
                                ft.Text(f"P(X≥x): {analisis['probabilidad_mayor_igual']:.6f}", size=10),
                            ],
                            spacing=2,
                            expand=True
                        ),
                        ft.Column(
                            controls=[
                                ft.Text("Estadísticos:", size=11, weight=ft.FontWeight.BOLD),
                                ft.Text(f"μ: {analisis['media']:.4f}", size=10),
                                ft.Text(f"σ²: {analisis['varianza']:.6f}", size=10),
                                ft.Text(f"σ: {analisis['desviacion_estandar']:.6f}", size=10),
                            ],
                            spacing=2,
                            expand=True
                        )
                    ],
                    spacing=15
                ),
                ft.Row(
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.DELETE,
                            icon_color="red",
                            on_click=lambda e, aid=analisis['id']: self.eliminar_analisis(aid)
                        )
                    ]
                )
            ],
            spacing=10
        )

        return ft.Container(
            content=contenido,
            padding=15,
            border_radius=10,
            border=ft.border.all(1, "#2E86AB"),
            bgcolor="#f0f7fc",
            margin=ft.margin.only(bottom=10)
        )

    def _crear_tarjeta_simulacion(self, simulacion: dict) -> ft.Container:
        """
        Crea una tarjeta con los datos de una simulación.

        Args:
            simulacion (dict): Datos de la simulación

        Returns:
            ft.Container: Tarjeta formateada
        """
        fecha = simulacion['fecha'].split('.')[0]

        contenido = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(f"ID: {simulacion['id']}", size=12, weight=ft.FontWeight.BOLD, color="#A23B72"),
                        ft.Text(f"{fecha}", size=11, color="#999")
                    ],
                    spacing=20
                ),
                ft.Row(
                    controls=[
                        ft.Column(
                            controls=[
                                ft.Text("Parámetros del Lote:", size=11, weight=ft.FontWeight.BOLD),
                                ft.Text(f"N (tamaño lote): {simulacion['N']}", size=10),
                                ft.Text(f"K (defectuosos): {simulacion['K']}", size=10),
                                ft.Text(f"n (muestra): {simulacion['n']}", size=10),
                            ],
                            spacing=2,
                            expand=True
                        ),
                        ft.Column(
                            controls=[
                                ft.Text("Resultado:", size=11, weight=ft.FontWeight.BOLD),
                                ft.Text(f"Defectuosos encontrados: {simulacion['defectuosos_encontrados']}", size=10),
                                ft.Text(f"P teórica: {simulacion['probabilidad_teorica']:.6f}", size=10),
                            ],
                            spacing=2,
                            expand=True
                        )
                    ],
                    spacing=15
                )
            ],
            spacing=10
        )

        return ft.Container(
            content=contenido,
            padding=15,
            border_radius=10,
            border=ft.border.all(1, "#A23B72"),
            bgcolor="#fdf0f7",
            margin=ft.margin.only(bottom=10)
        )

    def eliminar_analisis(self, analisis_id: int):
        """
        Elimina un análisis del historial.
        """
        try:
            if self.db.eliminar_analisis(analisis_id):
                self.actualizar_datos(None)
                self.mostrar_mensaje("Análisis eliminado correctamente")
            else:
                self.mostrar_error("No se pudo eliminar el análisis")
        except Exception as ex:
            self.mostrar_error(f"Error: {str(ex)}")

    def limpiar_historial(self, e: ft.ControlEvent):
        """
        Limpia todo el historial después de confirmación.
        """
        dlg = ft.AlertDialog(
            title=ft.Text("Confirmar eliminación"),
            content=ft.Text("¿Estás seguro de que deseas limpiar todo el historial? Esta acción no se puede deshacer."),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda x: self.cerrar_dialogo(dlg)),
                ft.TextButton(
                    "Eliminar Todo",
                    on_click=lambda x: self.confirmar_limpiar(dlg),
                    style=ft.ButtonStyle(color="red")
                )
            ]
        )
        self.page.dialog = dlg
        dlg.open = True
        self.page.update()

    def confirmar_limpiar(self, dlg):
        """
        Confirma y ejecuta la limpieza del historial.
        """
        try:
            self.db.limpiar_historial()
            dlg.open = False
            self.page.update()
            self.actualizar_datos(None)
            self.mostrar_mensaje("Historial limpiado correctamente")
        except Exception as ex:
            self.mostrar_error(f"Error: {str(ex)}")

    def cerrar_dialogo(self, dlg):
        """
        Cierra un diálogo.
        """
        dlg.open = False
        self.page.update()

    def cerrar_ventana(self, e: ft.ControlEvent):
        """
        Cierra la ventana de historial.
        """
        if self.en_cerrar_callback:
            self.en_cerrar_callback()

    def mostrar_mensaje(self, mensaje: str):
        """
        Muestra un mensaje de éxito.
        """
        dlg = ft.AlertDialog(
            title=ft.Text("Éxito"),
            content=ft.Text(mensaje),
            actions=[
                ft.TextButton("OK", on_click=lambda e: self.cerrar_dialogo(dlg))
            ]
        )
        self.page.dialog = dlg
        dlg.open = True
        self.page.update()

    def mostrar_error(self, mensaje: str):
        """
        Muestra un mensaje de error.
        """
        dlg = ft.AlertDialog(
            title=ft.Text("Error"),
            content=ft.Text(mensaje),
            actions=[
                ft.TextButton("OK", on_click=lambda e: self.cerrar_dialogo(dlg))
            ]
        )
        self.page.dialog = dlg
        dlg.open = True
        self.page.update()
