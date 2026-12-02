import os
from contextlib import contextmanager
import mysql.connector

@contextmanager
def obtener_conexion():
    conexion = mysql.connector.connect(
        host=os.getenv('DB_HOST', '127.0.0.1'),
        port=int(os.getenv('DB_PORT', '3306')),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', ''),
        database=os.getenv('DB_NAME', 'cine_paradiso'),
    )
    cursor = conexion.cursor()
    try:
        cursor.execute("SET time_zone = '-03:00'")
        yield conexion
    finally:
        cursor.close()
        conexion.close()

def consultar_todos(sql: str, parametros: tuple=()) -> list:
    with obtener_conexion() as conexion:
        cursor = conexion.cursor(dictionary=True)
        try:
            cursor.execute(sql, parametros)
            return cursor.fetchall()
        finally:
            cursor.close()

def consultar_uno(sql: str, parametros: tuple=()) -> dict | None:
    with obtener_conexion() as conexion:
        cursor = conexion.cursor(dictionary=True)
        try:
            cursor.execute(sql, parametros)
            return cursor.fetchone()
        finally:
            cursor.close()

def ejecutar(sql: str, parametros: tuple=()) -> tuple[int, int]:
    with obtener_conexion() as conexion:
        cursor = conexion.cursor()
        try:
            cursor.execute(sql, parametros)
            identificador, filas = (cursor.lastrowid, cursor.rowcount)
            conexion.commit()
            return (identificador, filas)
        except Exception:
            conexion.rollback()
            raise
        finally:
            cursor.close()

def ejecutar_muchos(sql: str, parametros: list[tuple] = []) -> int:
    with obtener_conexion() as conexion:
        cursor = conexion.cursor()
        try:
            cursor.executemany(sql, parametros)
            filas_afectadas = cursor.rowcount
            conexion.commit()
            return filas_afectadas
        except Exception:
            conexion.rollback()
            raise
        finally:
            cursor.close()
