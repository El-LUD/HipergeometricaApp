"""
Módulo de Generación de Reportes PDF

Este módulo utiliza ReportLab para generar reportes PDF profesionales
con los análisis de la distribución hipergeométrica.
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from datetime import datetime
import os


class GeneradorPDF:
    """
    Clase que genera reportes PDF profesionales de los análisis.
    """

    def __init__(self, tamaño_pagina=letter):
        """
        Inicializa el generador de PDF.

        Args:
            tamaño_pagina: Tamaño de página (letter o A4)
        """
        self.tamaño_pagina = tamaño_pagina
        self.ancho, self.alto = tamaño_pagina

    def generar_reporte_analisis(
        self,
        datos_analisis: dict,
        tabla_probabilidades: list,
        ruta_grafica: str = None,
        ruta_salida: str = "reports/reporte_analisis.pdf",
        opciones: dict = None
    ) -> bool:
        """
        Genera un reporte PDF completo de un análisis.

        Args:
            datos_analisis (dict): Diccionario con los datos del análisis
            tabla_probabilidades (list): Lista con la tabla de probabilidades
            ruta_grafica (str): Ruta de la imagen de la gráfica (opcional)
            ruta_salida (str): Ruta donde guardar el PDF

        Returns:
            bool: True si se generó correctamente
        """
        try:
            if opciones is None:
                opciones = {
                    "datos": True,
                    "estadisticas": True,
                    "tabla": True,
                    "grafica": True
                }
            # Crear carpeta si no existe
            os.makedirs(os.path.dirname(ruta_salida) if os.path.dirname(ruta_salida) else '.', exist_ok=True)

            # Crear documento PDF
            doc = SimpleDocTemplate(ruta_salida, pagesize=self.tamaño_pagina,
                                   rightMargin=0.5*inch, leftMargin=0.5*inch,
                                   topMargin=0.75*inch, bottomMargin=0.75*inch)

            # Lista de elementos del documento
            elementos = []

            # Obtener estilos
            estilos = getSampleStyleSheet()

            # Crear estilos personalizados
            estilo_titulo = ParagraphStyle(
                'CustomTitle',
                parent=estilos['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#2E86AB'),
                spaceAfter=6,
                alignment=TA_CENTER,
                fontName='Helvetica-Bold'
            )

            estilo_subtitulo = ParagraphStyle(
                'CustomSubtitle',
                parent=estilos['Heading2'],
                fontSize=14,
                textColor=colors.HexColor('#A23B72'),
                spaceAfter=12,
                spaceBefore=12,
                alignment=TA_LEFT,
                fontName='Helvetica-Bold'
            )

            estilo_normal = ParagraphStyle(
                'CustomNormal',
                parent=estilos['BodyText'],
                fontSize=11,
                alignment=TA_LEFT,
                spaceAfter=6
            )

            # Título
            elementos.append(Paragraph("REPORTE DE ANÁLISIS", estilo_titulo))
            elementos.append(Paragraph("Control de Calidad en Fábrica - Distribución Hipergeométrica",
                                      estilos['Heading3']))
            elementos.append(Spacer(1, 0.3*inch))

            # Información general
            fecha_actual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            elementos.append(Paragraph(f"<b>Fecha de Generación:</b> {fecha_actual}", estilo_normal))
            elementos.append(Spacer(1, 0.2*inch))

            # Sección de Parámetros
            if opciones.get("datos", True):
                elementos.append(
                    Paragraph(
                        "1. PARÁMETROS DE LA DISTRIBUCIÓN",
                        estilo_subtitulo
                    )
                )

               

            datos_parametros = [
                ['Parámetro', 'Símbolo', 'Valor'],
                ['Tamaño del lote', 'N', str(datos_analisis.get('N', 'N/A'))],
                ['Productos defectuosos', 'K', str(datos_analisis.get('K', 'N/A'))],
                ['Tamaño de muestra', 'n', str(datos_analisis.get('n', 'N/A'))],
                ['Defectuosos a analizar', 'x', str(datos_analisis.get('x', 'N/A'))]
            ]

            tabla_parametros = Table(datos_parametros, colWidths=[2.5*inch, 0.8*inch, 1.5*inch])
            tabla_parametros.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2E86AB')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 11),
            ]))

            elementos.append(tabla_parametros)
            elementos.append(Spacer(1, 0.3*inch))

            if opciones.get("estadisticas", True):

                # Sección de Probabilidades
                elementos.append(
                    Paragraph(
                        "2. PROBABILIDADES CALCULADAS",
                        estilo_subtitulo
                    )
                ) 

                prob_datos = [
                    ['Tipo de Probabilidad', 'Símbolo', 'Valor'],
                    ['Exacta', 'P(X=x)', f"{datos_analisis.get('probabilidad_exacta', 0):.6f}"],
                    ['Menor que', 'P(X<x)', f"{datos_analisis.get('probabilidad_menor', 0):.6f}"],
                    ['Menor o igual que', 'P(X≤x)', f"{datos_analisis.get('probabilidad_menor_igual', 0):.6f}"],
                    ['Mayor que', 'P(X>x)', f"{datos_analisis.get('probabilidad_mayor', 0):.6f}"],
                    ['Mayor o igual que', 'P(X≥x)', f"{datos_analisis.get('probabilidad_mayor_igual', 0):.6f}"]
                ]

                tabla_probabilidades_reporte = Table(prob_datos, colWidths=[2.5*inch, 1*inch, 1.3*inch])
                tabla_probabilidades_reporte.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#A23B72')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 11),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.lightblue),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black),
                    ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                    ('FONTSIZE', (0, 1), (-1, -1), 10),
                ]))

                elementos.append(tabla_probabilidades_reporte)
                elementos.append(Spacer(1, 0.3*inch))

                # Sección de Estadísticos
                elementos.append(
                    Paragraph(
                        "3. ESTADÍSTICOS DE LA DISTRIBUCIÓN",
                        estilo_subtitulo
                    )
                )

                stats_datos = [
                    ['Estadístico', 'Símbolo', 'Valor'],
                    ['Media', 'μ', f"{datos_analisis.get('media', 0):.4f}"],
                    ['Varianza', 'σ²', f"{datos_analisis.get('varianza', 0):.6f}"],
                    ['Desviación Estándar', 'σ', f"{datos_analisis.get('desviacion_estandar', 0):.6f}"]
                ]

                tabla_stats = Table(stats_datos, colWidths=[2.5*inch, 1*inch, 1.3*inch])
                tabla_stats.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#F18F01')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 11),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.lightgreen),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black),
                    ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                    ('FONTSIZE', (0, 1), (-1, -1), 10),
                ]))

                elementos.append(tabla_stats)
                if opciones.get("tabla", True):

                    elementos.append(PageBreak())

                    elementos.append(
                        Paragraph(
                            "4. TABLA DETALLADA DE PROBABILIDADES",
                            estilo_subtitulo
                        )
                    )
                    tabla_detallada_datos = [
                        ['x', 'P(X=x)', 'P(X≤x)', 'P(X≥x)']
                    ]

                    for fila in tabla_probabilidades:
                        tabla_detallada_datos.append([
                            str(fila.get('x', '')),
                            f"{fila.get('P(X=x)', 0):.6f}",
                            f"{fila.get('P(X<=x)', 0):.6f}",
                            f"{fila.get('P(X>=x)', 0):.6f}"
                        ])

                    tabla_detallada = Table(tabla_detallada_datos, colWidths=[1*inch, 1.5*inch, 1.5*inch, 1.5*inch])
                    tabla_detallada.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2E86AB')),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, 0), 10),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
                        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                        ('FONTSIZE', (0, 1), (-1, -1), 9),
                    ]))

                    elementos.append(tabla_detallada)
                
                # Agregar gráfica si existe
                if (
                    opciones.get("grafica", True)
                    and ruta_grafica
                    and os.path.exists(ruta_grafica)
                ):
                    elementos.append(Spacer(1, 0.3*inch))
                    elementos.append(PageBreak())
                    elementos.append(Paragraph("5. GRÁFICA DE LA DISTRIBUCIÓN", estilo_subtitulo))
                    try:
                        img = Image(ruta_grafica, width=6*inch, height=3.6*inch)
                        elementos.append(img)
                    except Exception as e:
                        elementos.append(Paragraph(f"<i>No se pudo incluir la gráfica: {str(e)}</i>", estilo_normal))

                # Construir el PDF
                doc.build(elementos)
                return True

        except Exception as e:
                print(f"Error al generar PDF: {e}")
                return False

    def generar_reporte_simulacion(self, datos_simulacion: dict,
                                  ruta_salida: str = "reports/reporte_simulacion.pdf") -> bool:
        """
        Genera un reporte PDF de una simulación.

        Args:
            datos_simulacion (dict): Diccionario con los datos de la simulación
            ruta_salida (str): Ruta donde guardar el PDF

        Returns:
            bool: True si se generó correctamente
        """
        try:
            os.makedirs(os.path.dirname(ruta_salida) if os.path.dirname(ruta_salida) else '.', exist_ok=True)

            doc = SimpleDocTemplate(ruta_salida, pagesize=self.tamaño_pagina,
                                   rightMargin=0.5*inch, leftMargin=0.5*inch,
                                   topMargin=0.75*inch, bottomMargin=0.75*inch)

            elementos = []
            estilos = getSampleStyleSheet()

            estilo_titulo = ParagraphStyle(
                'CustomTitle',
                parent=estilos['Heading1'],
                fontSize=20,
                textColor=colors.HexColor('#2E86AB'),
                spaceAfter=12,
                alignment=TA_CENTER
            )

            elementos.append(Paragraph("REPORTE DE SIMULACIÓN", estilo_titulo))
            elementos.append(Paragraph("Inspección de Lote - Control de Calidad", estilos['Heading3']))
            elementos.append(Spacer(1, 0.3*inch))

            fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            elementos.append(Paragraph(f"<b>Fecha:</b> {fecha}", estilos['Normal']))
            elementos.append(Spacer(1, 0.2*inch))

            # Datos de simulación
            sim_datos = [
                ['Parámetro', 'Valor'],
                ['Tamaño del lote (N)', str(datos_simulacion.get('N', 'N/A'))],
                ['Productos defectuosos (K)', str(datos_simulacion.get('K', 'N/A'))],
                ['Tamaño de muestra (n)', str(datos_simulacion.get('n', 'N/A'))],
                ['Defectuosos encontrados', str(datos_simulacion.get('defectuosos_encontrados', 'N/A'))],
                ['Probabilidad teórica', f"{datos_simulacion.get('probabilidad_teorica', 0):.6f}"]
            ]

            tabla_sim = Table(sim_datos, colWidths=[3*inch, 2*inch])
            tabla_sim.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2E86AB')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ]))

            elementos.append(tabla_sim)
            doc.build(elementos)
            return True

        except Exception as e:
            print(f"Error al generar PDF de simulación: {e}")
            return False
