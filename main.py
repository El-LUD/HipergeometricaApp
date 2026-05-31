"""
APLICACIÓN DE CONTROL DE CALIDAD EN FÁBRICA
===========================================

Sistema de Análisis de Defectos usando Distribución Hipergeométrica

Esta aplicación permite:
- Calcular probabilidades de defectos en muestras de lotes
- Generar gráficas y tablas de distribuciones
- Simular inspecciones
- Guardar historial de análisis
- Exportar reportes en PDF

Desarrollador: Sistema de Control de Calidad
Versión: 1.0
Fecha: 2025

Tecnologías:
- Flet: Framework GUI multiplataforma
- SciPy: Cálculos estadísticos
- Matplotlib: Generación de gráficas
- SQLite: Almacenamiento de datos
- ReportLab: Generación de PDFs
"""

import flet as ft
from views.inicio import PantallaInicio
from views.historial import PantallaHistorial


def main(page: ft.Page):
    """
    Función principal que configura y lanza la aplicación.

    Args:
        page (ft.Page): Página principal de Flet
    """

    # Configuración de la página
    page.title = "Control de Calidad en Fábrica"
    page.window_width = 1200
    page.window_height = 800
    page.theme_mode = ft.ThemeMode.LIGHT

    # Tema personalizado
    page.theme = ft.Theme(
        color_scheme=ft.ColorScheme(
            primary="#2E86AB",
            secondary="#A23B72",
            tertiary="#F18F01",
            error="#C73E1D"
        )
    )

    # Variables globales
    pantalla_actual = {"tipo": "inicio"}  # inicio o historial

    # ==================== NAVEGACIÓN ====================
    def navegar(tipo_pantalla: str):
        """
        Cambia entre pantallas.

        Args:
            tipo_pantalla (str): Tipo de pantalla ('inicio' o 'historial')
        """
        pantalla_actual["tipo"] = tipo_pantalla
        page.clean()

        if tipo_pantalla == "inicio":
            pantalla_inicio = PantallaInicio(page, callback_historial=lambda: navegar("historial"))
            ui_inicio = pantalla_inicio.construir_ui()
            page.add(ui_inicio)
        else:
            pantalla_historial = PantallaHistorial(page, en_cerrar_callback=lambda: navegar("inicio"))
            ui_historial = pantalla_historial.construir_ui()
            page.add(ui_historial)

    # ==================== MOSTRAR PANTALLA INICIAL ====================
    navegar("inicio")


if __name__ == "__main__":
    """
    Punto de entrada de la aplicación.
    Utiliza flet.app() para ejecutar la interfaz gráfica.
    """
    ft.app(target=main, assets_dir="assets")
