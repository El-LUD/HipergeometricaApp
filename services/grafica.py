"""
Módulo de Generación de Gráficas

Este módulo utiliza Matplotlib para generar gráficas de la distribución
hipergeométrica y guardarlas como imágenes.
"""

import matplotlib.pyplot as plt
import matplotlib
from matplotlib.figure import Figure
import io
import os

# Usar backend que no requiere pantalla
matplotlib.use('Agg')

# Configuración de estilo profesional
plt.style.use('seaborn-v0_8-darkgrid')


class GeneradorGraficas:
    """
    Clase que genera gráficas profesionales de la distribución hipergeométrica.
    """

    def __init__(self, tamaño_figura: tuple = (10, 6), dpi: int = 100):
        """
        Inicializa el generador de gráficas.

        Args:
            tamaño_figura (tuple): Tamaño de la figura (ancho, alto)
            dpi (int): Resolución de la imagen
        """
        self.tamaño_figura = tamaño_figura
        self.dpi = dpi
        self.colores = {
            'principal': '#2E86AB',
            'secundario': '#A23B72',
            'acento': '#F18F01',
            'neutro': '#C73E1D'
        }

    def generar_distribucion(self, x_valores: list, probabilidades: list,
                             titulo: str = "Distribución Hipergeométrica",
                             guardar_ruta: str = None) -> Figure:
        """
        Genera una gráfica de barras de la distribución hipergeométrica.

        Args:
            x_valores (list): Valores de x (defectuosos encontrados)
            probabilidades (list): Probabilidades correspondientes
            titulo (str): Título de la gráfica
            guardar_ruta (str): Ruta donde guardar la imagen (opcional)

        Returns:
            Figure: Figura de Matplotlib
        """
        fig, ax = plt.subplots(figsize=self.tamaño_figura, dpi=self.dpi)

        # Crear gráfica de barras
        barras = ax.bar(x_valores, probabilidades, color=self.colores['principal'],
                       edgecolor='black', linewidth=1.2, alpha=0.8)

        # Agregar valores sobre las barras
        for barra, prob in zip(barras, probabilidades):
            altura = barra.get_height()
            ax.text(barra.get_x() + barra.get_width()/2., altura,
                   f'{prob:.4f}', ha='center', va='bottom', fontsize=9)

        # Configurar etiquetas y título
        ax.set_xlabel('Número de Defectuosos (x)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Probabilidad P(X=x)', fontsize=12, fontweight='bold')
        ax.set_title(titulo, fontsize=14, fontweight='bold', pad=20)

        # Configurar grid
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)

        # Ajustar layout
        plt.tight_layout()

        # Guardar si se proporciona ruta
        if guardar_ruta:
            os.makedirs(os.path.dirname(guardar_ruta) if os.path.dirname(guardar_ruta) else '.', exist_ok=True)
            fig.savefig(guardar_ruta, dpi=self.dpi, bbox_inches='tight')

        return fig

    def generar_distribucion_acumulada(self, x_valores: list,
                                      prob_acumulada: list,
                                      titulo: str = "Distribución Acumulada (P(X≤x))",
                                      guardar_ruta: str = None) -> Figure:
        """
        Genera una gráfica de la distribución acumulada.

        Args:
            x_valores (list): Valores de x
            prob_acumulada (list): Probabilidades acumuladas
            titulo (str): Título de la gráfica
            guardar_ruta (str): Ruta donde guardar la imagen

        Returns:
            Figure: Figura de Matplotlib
        """
        fig, ax = plt.subplots(figsize=self.tamaño_figura, dpi=self.dpi)

        # Crear gráfica de línea escalonada
        ax.step(x_valores, prob_acumulada, where='post', marker='o',
               markersize=8, linewidth=2.5, color=self.colores['secundario'],
               markerfacecolor=self.colores['acento'], markeredgewidth=1.5)

        # Rellenar área bajo la línea
        ax.fill_between(x_valores, prob_acumulada, alpha=0.2,
                       color=self.colores['secundario'], step='post')

        # Configurar etiquetas y título
        ax.set_xlabel('Número de Defectuosos (x)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Probabilidad Acumulada', fontsize=12, fontweight='bold')
        ax.set_title(titulo, fontsize=14, fontweight='bold', pad=20)
        ax.set_ylim([-0.05, 1.05])

        # Configurar grid
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)

        # Ajustar layout
        plt.tight_layout()

        # Guardar si se proporciona ruta
        if guardar_ruta:
            os.makedirs(os.path.dirname(guardar_ruta) if os.path.dirname(guardar_ruta) else '.', exist_ok=True)
            fig.savefig(guardar_ruta, dpi=self.dpi, bbox_inches='tight')

        return fig

    def generar_comparativa(self, x_valores: list, probabilidades_exactas: list,
                           probabilidades_acumuladas: list,
                           titulo: str = "Probabilidad Exacta vs Acumulada",
                           guardar_ruta: str = None) -> Figure:
        """
        Genera una gráfica comparativa de probabilidades exactas y acumuladas.

        Args:
            x_valores (list): Valores de x
            probabilidades_exactas (list): Probabilidades exactas P(X=x)
            probabilidades_acumuladas (list): Probabilidades acumuladas P(X≤x)
            titulo (str): Título de la gráfica
            guardar_ruta (str): Ruta donde guardar la imagen

        Returns:
            Figure: Figura de Matplotlib
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), dpi=self.dpi)

        # Gráfica 1: Probabilidades exactas
        ax1.bar(x_valores, probabilidades_exactas, color=self.colores['principal'],
               edgecolor='black', linewidth=1, alpha=0.8)
        ax1.set_xlabel('Número de Defectuosos (x)', fontsize=11, fontweight='bold')
        ax1.set_ylabel('Probabilidad', fontsize=11, fontweight='bold')
        ax1.set_title('Probabilidad Exacta P(X=x)', fontsize=12, fontweight='bold')
        ax1.grid(True, alpha=0.3, linestyle='--')

        # Gráfica 2: Probabilidades acumuladas
        ax2.step(x_valores, probabilidades_acumuladas, where='post', marker='o',
                markersize=6, linewidth=2, color=self.colores['secundario'],
                markerfacecolor=self.colores['acento'])
        ax2.fill_between(x_valores, probabilidades_acumuladas, alpha=0.2,
                        color=self.colores['secundario'], step='post')
        ax2.set_xlabel('Número de Defectuosos (x)', fontsize=11, fontweight='bold')
        ax2.set_ylabel('Probabilidad Acumulada', fontsize=11, fontweight='bold')
        ax2.set_title('Probabilidad Acumulada P(X≤x)', fontsize=12, fontweight='bold')
        ax2.set_ylim([-0.05, 1.05])
        ax2.grid(True, alpha=0.3, linestyle='--')

        plt.suptitle(titulo, fontsize=14, fontweight='bold', y=1.00)
        plt.tight_layout()

        # Guardar si se proporciona ruta
        if guardar_ruta:
            os.makedirs(os.path.dirname(guardar_ruta) if os.path.dirname(guardar_ruta) else '.', exist_ok=True)
            fig.savefig(guardar_ruta, dpi=self.dpi, bbox_inches='tight')

        return fig

    def obtener_imagen_como_bytes(self, fig: Figure) -> bytes:
        """
        Convierte una figura de Matplotlib a bytes para mostrar en Flet.

        Args:
            fig (Figure): Figura de Matplotlib

        Returns:
            bytes: Datos de la imagen en PNG
        """
        buffer = io.BytesIO()
        fig.savefig(buffer, format='png', dpi=self.dpi, bbox_inches='tight')
        buffer.seek(0)
        return buffer.getvalue()

    def cerrar_figura(self, fig: Figure) -> None:
        """
        Cierra una figura de Matplotlib para liberar memoria.

        Args:
            fig (Figure): Figura a cerrar
        """
        plt.close(fig)
