"""
Módulo : controlador.operaciones
Implementa operaciones CRUD y consultas sobre el modelo Libro.
Incluye manejo explícito de transacciones ( commit / rollback ) y cierres
de sesión.
"""
from typing import Iterable, Optional
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select, update, delete
from modelo.libro import Libro, SessionLocal

def agregar(titulo: str, autor: str, precio: float) -> Libro:
    """Crea un libro y confirma la transaccion"""
    session = SessionLocal()
    try:
        nuevo = Libro(titulo=titulo, autor=autor, precio=precio)
        session.add(nuevo)
        session.commit() # Si algo falla, se capturará y se hará rollback
        print(f"Agregado: {nuevo}")

    except SQLAlchemyError as e:
        session.rollback()
        print(f"Error al agregar.")
        print("Detalles:", e)
    finally:
        session.close()

def listar() -> Iterable[Libro]:
    """Retorna todos los libros ordenados por título"""
    session = SessionLocal()
    try:
        stmt = select(Libro).order_by(Libro.titulo.asc())
        resultados = session.execute(stmt).scalars().all()
        return resultados
    finally:
        session.close()

def actualizar_precio(titulo: str, nuevo_precio: float) -> bool:
    """
    Actualiza el precio del primer libro con ese título .
    Retorna True si se actualiz ó alg ún registro.
    """

    session = SessionLocal()
    try:
        stmt = (
            update(Libro)
            .where(Libro.titulo == titulo)
            .values(precio=nuevo_precio)
        )
        result = session.execute(stmt)
        session.commit()
        return result.rowcount > 0
    except SQLAlchemyError as e:
        session.rollback()
        print(f"Error en actualizacion. Transaccion revertida")
        print("Detalles:", e)
        return False
    finally:
        session.close()    

def eliminar_por_titulo(titulo: str) -> int:
    """
    Elimina todos los libros con ese título.
    Retorna la cantidad de registros eliminados.
    """
    session = SessionLocal()
    try:
        stmt = delete(Libro).where(Libro.titulo == titulo)
        result = session.execute(stmt)
        session.commit()
        return result.rowcount or 0
    except SQLAlchemyError as e:
        session.rollback()
        print(f"Error en eliminacion. Transaccion revertida")
        print("Detalles:", e)
        return 0
    finally:
        session.close()

from modelo.libro import Libro, Categoria, SessionLocal

def agregar_categoria(nombre: str) -> None:
    """Crea una nueva categoría"""
    session = SessionLocal()
    try:
        nueva = Categoria(nombre=nombre)
        session.add(nueva)
        session.commit()
        print(f"Categoría agregada: {nueva}")
    except Exception as e:
        session.rollback()
        print("Error al agregar la categoría:", e)
    finally:
        session.close()


def listar_categorias():
    """Lista todas las categorías existentes"""
    session = SessionLocal()
    try:
        return session.query(Categoria).order_by(Categoria.id.asc()).all()
    finally:
        session.close()


def buscar_libros_por_categoria(nombre_categoria: str):
    """Muestra todos los libros de una categoría"""
    session = SessionLocal()
    try:
        categoria = session.query(Categoria).filter_by(nombre=nombre_categoria).first()
        if categoria:
            return categoria.libros
        else:
            print("No existe esa categoría.")
            return []
    finally:
        session.close()
