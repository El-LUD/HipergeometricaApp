import sqlite3
from datetime import datetime
from typing import List, Dict
import os

class GestorBaseDatos:
    """
    Clase que gestiona la base de datos SQLite para el historial de análisis.
    """

    def __init__(self, ruta_db: str = "database/calidad.db"):
        """
        Inicializa la conexión a la base de datos.
        """
        self.ruta_db = ruta_db

        print("Base de datos:", os.path.abspath(self.ruta_db))

        os.makedirs(
            os.path.dirname(ruta_db) if os.path.dirname(ruta_db) else '.',
            exist_ok=True
        )

        self.crear_tablas()

    def obtener_conexion(self):
        """
        Obtiene una conexión a la base de datos.
        """
        try:
            conexion = sqlite3.connect(self.ruta_db)
            conexion.row_factory = sqlite3.Row
            return conexion
        except sqlite3.Error as e:
            raise Exception(f"Error al conectar a la base de datos: {e}")

    def crear_tablas(self) -> None:
        """
        Crea las tablas necesarias si no existen.
        Verifica existencia antes de crear para evitar errores de tabla duplicada.
        
        CORRECCIÓN SQLite: Columnas renombradas para evitar conflictos case-insensitive
        - N → tamaño_lote (El conflicto N/n fue resuelto)
        - K → cant_defectuosos
        - n → tamaño_muestra
        - x → objetivo_defectos
        """
        conexion = self.obtener_conexion()
        cursor = conexion.cursor()

        try:
            # CORRECCIÓN FLET 0.28.3: Agregar IF NOT EXISTS
            # CORRECCIÓN DB: Renombrar columnas para evitar conflictos SQLite case-insensitive
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS analisis (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    tamaño_lote INTEGER NOT NULL,
                    cant_defectuosos INTEGER NOT NULL,
                    tamaño_muestra INTEGER NOT NULL,
                    objetivo_defectos INTEGER NOT NULL,
                    probabilidad_exacta REAL,
                    probabilidad_menor REAL,
                    probabilidad_menor_igual REAL,
                    probabilidad_mayor REAL,
                    probabilidad_mayor_igual REAL,
                    media REAL,
                    varianza REAL,
                    desviacion_estandar REAL
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS simulaciones (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    tamaño_lote INTEGER NOT NULL,
                    cant_defectuosos INTEGER NOT NULL,
                    tamaño_muestra INTEGER NOT NULL,
                    defectuosos_encontrados INTEGER,
                    probabilidad_teorica REAL
                )
            """)

            conexion.commit()
            print("✓ Tablas de base de datos inicializadas correctamente")

        except sqlite3.Error as e:
            # Si el error es porque la tabla ya existe, no lanzar excepción
            if "already exists" in str(e).lower():
                print("✓ Tablas ya existen, utilizando base de datos existente")
            else:
                raise Exception(f"Error al crear tablas: {e}")

        finally:
            conexion.close()

    def guardar_analisis(self, N: int, K: int, n: int, x: int,
                        p_exacta: float, p_menor: float, p_menor_igual: float,
                        p_mayor: float, p_mayor_igual: float,
                        media: float, varianza: float, desv_est: float) -> int:
        """
        Guarda un análisis en la base de datos.

        Args:
            N, K, n, x: Parámetros del análisis
            p_exacta, p_menor, p_menor_igual, p_mayor, p_mayor_igual: Probabilidades
            media, varianza, desv_est: Estadísticos

        Returns:
            int: ID del análisis guardado
        """
        conexion = self.obtener_conexion()
        cursor = conexion.cursor()

        try:
            cursor.execute("""
                INSERT INTO analisis 
                (tamaño_lote, cant_defectuosos, tamaño_muestra, objetivo_defectos,
                 probabilidad_exacta, probabilidad_menor, probabilidad_menor_igual, 
                 probabilidad_mayor, probabilidad_mayor_igual,
                 media, varianza, desviacion_estandar)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (N, K, n, x, p_exacta, p_menor, p_menor_igual,
                  p_mayor, p_mayor_igual, media, varianza, desv_est))

            conexion.commit()
            analisis_id = cursor.lastrowid
            return analisis_id
        except sqlite3.Error as e:
            raise Exception(f"Error al guardar análisis: {e}")
        finally:
            conexion.close()

    def guardar_simulacion(self, N: int, K: int, n: int,
                          defectuosos_encontrados: int,
                          probabilidad_teorica: float) -> int:
        """
        Guarda una simulación en la base de datos.

        Args:
            N, K, n: Parámetros
            defectuosos_encontrados: Resultado de la simulación
            probabilidad_teorica: Probabilidad teórica

        Returns:
            int: ID de la simulación guardada
        """
        conexion = self.obtener_conexion()
        cursor = conexion.cursor()

        try:
            cursor.execute("""
                INSERT INTO simulaciones 
                (tamaño_lote, cant_defectuosos, tamaño_muestra, 
                 defectuosos_encontrados, probabilidad_teorica)
                VALUES (?, ?, ?, ?, ?)
            """, (N, K, n, defectuosos_encontrados, probabilidad_teorica))

            conexion.commit()
            simulacion_id = cursor.lastrowid
            return simulacion_id
        except sqlite3.Error as e:
            raise Exception(f"Error al guardar simulación: {e}")
        finally:
            conexion.close()

    def obtener_analisis(self, limite: int = 100) -> List[Dict]:
        """
        Obtiene el historial de análisis.

        Args:
            limite (int): Número máximo de registros a obtener

        Returns:
            List[Dict]: Lista de análisis
        """
        conexion = self.obtener_conexion()
        cursor = conexion.cursor()

        try:
            cursor.execute("""
                SELECT * FROM analisis 
                ORDER BY fecha DESC 
                LIMIT ?
            """, (limite,))

            resultados = cursor.fetchall()
            analisis = []

            for fila in resultados:
                analisis.append({
                    'id': fila['id'],
                    'fecha': fila['fecha'],
                    'N': fila['tamaño_lote'],
                    'K': fila['cant_defectuosos'],
                    'n': fila['tamaño_muestra'],
                    'x': fila['objetivo_defectos'],
                    'probabilidad_exacta': fila['probabilidad_exacta'],
                    'probabilidad_menor': fila['probabilidad_menor'],
                    'probabilidad_menor_igual': fila['probabilidad_menor_igual'],
                    'probabilidad_mayor': fila['probabilidad_mayor'],
                    'probabilidad_mayor_igual': fila['probabilidad_mayor_igual'],
                    'media': fila['media'],
                    'varianza': fila['varianza'],
                    'desviacion_estandar': fila['desviacion_estandar']
                })

            return analisis
        except sqlite3.Error as e:
            raise Exception(f"Error al obtener análisis: {e}")
        finally:
            conexion.close()

    def obtener_simulaciones(self, limite: int = 100) -> List[Dict]:
        """
        Obtiene el historial de simulaciones.

        Args:
            limite (int): Número máximo de registros a obtener

        Returns:
            List[Dict]: Lista de simulaciones
        """
        conexion = self.obtener_conexion()
        cursor = conexion.cursor()

        try:
            cursor.execute("""
                SELECT * FROM simulaciones 
                ORDER BY fecha DESC 
                LIMIT ?
            """, (limite,))

            resultados = cursor.fetchall()
            simulaciones = []

            for fila in resultados:
                simulaciones.append({
                    'id': fila['id'],
                    'fecha': fila['fecha'],
                    'N': fila['tamaño_lote'],
                    'K': fila['cant_defectuosos'],
                    'n': fila['tamaño_muestra'],
                    'defectuosos_encontrados': fila['defectuosos_encontrados'],
                    'probabilidad_teorica': fila['probabilidad_teorica']
                })

            return simulaciones
        except sqlite3.Error as e:
            raise Exception(f"Error al obtener simulaciones: {e}")
        finally:
            conexion.close()

    def obtener_estadisticas_analisis(self) -> Dict:
        """
        Obtiene estadísticas generales de los análisis.

        Returns:
            Dict: Diccionario con estadísticas
        """
        conexion = self.obtener_conexion()
        cursor = conexion.cursor()

        try:
            cursor.execute("SELECT COUNT(*) as total FROM analisis")
            total_analisis = cursor.fetchone()['total']

            cursor.execute("SELECT COUNT(DISTINCT tamaño_lote) as total_lotes FROM analisis")
            total_lotes = cursor.fetchone()['total_lotes']

            return {
                'total_analisis': total_analisis,
                'total_lotes_diferentes': total_lotes
            }
        except sqlite3.Error as e:
            raise Exception(f"Error al obtener estadísticas: {e}")
        finally:
            conexion.close()

    def eliminar_analisis(self, analisis_id: int) -> bool:
        """
        Elimina un análisis del historial.

        Args:
            analisis_id (int): ID del análisis a eliminar

        Returns:
            bool: True si se eliminó correctamente
        """
        conexion = self.obtener_conexion()
        cursor = conexion.cursor()

        try:
            cursor.execute("DELETE FROM analisis WHERE id = ?", (analisis_id,))
            conexion.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            raise Exception(f"Error al eliminar análisis: {e}")
        finally:
            conexion.close()

    def limpiar_historial(self) -> bool:
        """
        Limpia todo el historial de análisis y simulaciones.

        Returns:
            bool: True si se limpió correctamente
        """
        conexion = self.obtener_conexion()
        cursor = conexion.cursor()

        try:
            cursor.execute("DELETE FROM analisis")
            cursor.execute("DELETE FROM simulaciones")
            conexion.commit()
            return True
        except sqlite3.Error as e:
            raise Exception(f"Error al limpiar historial: {e}")
        finally:
            conexion.close()
