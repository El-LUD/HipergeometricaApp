"""
Módulo de cálculos de la Distribución Hipergeométrica

Este módulo implementa todos los cálculos estadísticos relacionados con
la distribución hipergeométrica, utilizada para analizar defectos en lotes
de producción sin reemplazo.

Fórmula: P(X=x) = [C(K,x) × C(N-K,n-x)] / C(N,n)

Donde:
- N: tamaño total de la población (lote)
- K: cantidad de elementos defectuosos en la población
- n: tamaño de la muestra seleccionada
- x: cantidad de defectuosos encontrados en la muestra
"""

import numpy as np
from scipy.stats import hypergeom
from scipy.special import comb
import warnings

warnings.filterwarnings('ignore')


class DistribucionHipergeometrica:
    """
    Clase que encapsula todos los cálculos de la distribución hipergeométrica.
    """

    def __init__(self, N: int, K: int, n: int):
        """
        Inicializa los parámetros de la distribución hipergeométrica.

        Args:
            N (int): Tamaño total de la población (lote)
            K (int): Cantidad de elementos defectuosos
            n (int): Tamaño de la muestra
        """
        self.N = N  # Población total
        self.K = K  # Defectuosos en la población
        self.n = n  # Tamaño de muestra
        
        # Crear el objeto de distribución de scipy
        self.dist = hypergeom(N, K, n)

    def validar_parametros(self) -> bool:
        """
        Valida que los parámetros sean válidos para la distribución.

        Returns:
            bool: True si son válidos, False si no
        """
        if self.N <= 0 or self.K < 0 or self.n <= 0:
            return False
        if self.K > self.N:
            return False
        if self.n > self.N:
            return False
        return True

    def obtener_mensaje_error(self) -> str:
        """
        Obtiene un mensaje descriptivo del error de validación.

        Returns:
            str: Mensaje de error
        """
        if self.N <= 0:
            return "El tamaño del lote (N) debe ser mayor a 0"
        if self.K < 0:
            return "Los productos defectuosos (K) no pueden ser negativos"
        if self.n <= 0:
            return "El tamaño de la muestra (n) debe ser mayor a 0"
        if self.K > self.N:
            return "Los productos defectuosos (K) no pueden exceder el tamaño del lote (N)"
        if self.n > self.N:
            return "El tamaño de la muestra (n) no puede exceder el tamaño del lote (N)"
        return "Parámetros inválidos"

    def probabilidad_exacta(self, x: int) -> float:
        """
        Calcula P(X = x): Probabilidad de encontrar exactamente x defectuosos.

        P(X=x) = [C(K,x) × C(N-K,n-x)] / C(N,n)

        Args:
            x (int): Cantidad de defectuosos buscados

        Returns:
            float: Probabilidad exacta
        """
        if x < 0 or x > self.n or x > self.K:
            return 0.0
        if self.n - x > self.N - self.K:
            return 0.0

        try:
            # Usar scipy para calcular
            return float(self.dist.pmf(x))
        except:
            return 0.0

    def probabilidad_menor(self, x: int) -> float:
        """
        Calcula P(X < x): Probabilidad de encontrar menos de x defectuosos.

        Args:
            x (int): Cantidad de defectuosos

        Returns:
            float: Probabilidad acumulada menor
        """
        if x <= 0:
            return 0.0
        try:
            return float(self.dist.cdf(x - 1))
        except:
            return 0.0

    def probabilidad_menor_igual(self, x: int) -> float:
        """
        Calcula P(X ≤ x): Probabilidad de encontrar x o menos defectuosos.

        Args:
            x (int): Cantidad de defectuosos

        Returns:
            float: Probabilidad acumulada menor o igual
        """
        if x < 0:
            return 0.0
        try:
            return float(self.dist.cdf(x))
        except:
            return 0.0

    def probabilidad_mayor(self, x: int) -> float:
        """
        Calcula P(X > x): Probabilidad de encontrar más de x defectuosos.

        Args:
            x (int): Cantidad de defectuosos

        Returns:
            float: Probabilidad acumulada mayor
        """
        try:
            return 1.0 - self.dist.cdf(x)
        except:
            return 0.0

    def probabilidad_mayor_igual(self, x: int) -> float:
        """
        Calcula P(X ≥ x): Probabilidad de encontrar x o más defectuosos.

        Args:
            x (int): Cantidad de defectuosos

        Returns:
            float: Probabilidad acumulada mayor o igual
        """
        try:
            return 1.0 - self.dist.cdf(x - 1)
        except:
            return 1.0

    def calcular_media(self) -> float:
        """
        Calcula la media (esperanza) de la distribución.

        μ = n × (K/N)

        Returns:
            float: Media de la distribución
        """
        return self.n * (self.K / self.N)

    def calcular_varianza(self) -> float:
        """
        Calcula la varianza de la distribución.

        σ² = n × (K/N) × (1 - K/N) × ((N-n)/(N-1))

        Returns:
            float: Varianza de la distribución
        """
        if self.N == 1:
            return 0.0
        
        p = self.K / self.N
        factor_finito = (self.N - self.n) / (self.N - 1)
        varianza = self.n * p * (1 - p) * factor_finito
        
        return max(0.0, varianza)  # Asegurar que no sea negativa por errores numéricos

    def calcular_desviacion_estandar(self) -> float:
        """
        Calcula la desviación estándar de la distribución.

        σ = √σ²

        Returns:
            float: Desviación estándar
        """
        varianza = self.calcular_varianza()
        return np.sqrt(varianza)

    def generar_tabla_probabilidades(self) -> list:
        """
        Genera una tabla con todos los posibles valores de x y sus probabilidades.

        Returns:
            list: Lista de diccionarios con formato:
                  [{'x': 0, 'P(X=x)': 0.1234, 'P(X<=x)': 0.1234, 'P(X>=x)': 1.0}, ...]
        """
        tabla = []
        
        # El rango de x va desde 0 hasta el mínimo entre K y n
        x_max = min(self.K, self.n)
        # El mínimo es el mayor entre 0 y (n - (N - K))
        x_min = max(0, self.n - (self.N - self.K))
        
        for x in range(x_min, x_max + 1):
            p_exacta = self.probabilidad_exacta(x)
            p_menor_igual = self.probabilidad_menor_igual(x)
            p_mayor_igual = self.probabilidad_mayor_igual(x)
            
            tabla.append({
                'x': x,
                'P(X=x)': p_exacta,
                'P(X<=x)': p_menor_igual,
                'P(X>=x)': p_mayor_igual
            })
        
        return tabla

    def obtener_datos_grafica(self) -> tuple:
        """
        Obtiene los datos necesarios para generar una gráfica.

        Returns:
            tuple: (valores_x, probabilidades)
        """
        tabla = self.generar_tabla_probabilidades()
        x_valores = [row['x'] for row in tabla]
        probabilidades = [row['P(X=x)'] for row in tabla]
        
        return x_valores, probabilidades

    def obtener_resumen(self) -> dict:
        """
        Obtiene un resumen completo de los parámetros y estadísticos.

        Returns:
            dict: Diccionario con todos los parámetros y cálculos
        """
        return {
            'N': self.N,
            'K': self.K,
            'n': self.n,
            'media': self.calcular_media(),
            'varianza': self.calcular_varianza(),
            'desviacion_estandar': self.calcular_desviacion_estandar()
        }
