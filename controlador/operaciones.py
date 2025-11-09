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
    
    """
    Agrega un nuevo libro a la base de datos.

    Arguments:
        titulo (str): Título del libro.
        autor (str): Autor del libro.
        precio (float): Precio del libro.

    Return:
        Libro: El objeto Libro agregado, o None si ocurrió un error.
    """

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
    
    """
    Retorna todos los libros registrados, ordenados por título.

    Arguments:
        None

    Return:
        Iterable[Libro]: Lista de objetos Libro.
    """

    session = SessionLocal()
    try:
        stmt = select(Libro).order_by(Libro.titulo.asc())
        resultados = session.execute(stmt).scalars().all()
        return resultados
    finally:
        session.close()

def actualizar_precio(titulo: str, nuevo_precio: float) -> bool:
    
    """
    Actualiza el precio del primer libro que coincida con el título dado.

    Arguments:
        titulo (str): Título del libro a actualizar.
        nuevo_precio (float): Nuevo valor del precio.

    Return:
        bool: True si el libro fue actualizado, False si no se encontró.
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
    Elimina todos los libros que coincidan con el título indicado.

    Arguments:
        titulo (str): Título del libro a eliminar.

    Return:
        int: Número de registros eliminados.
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
    
    """
    Crea una nueva categoría en la base de datos.

    Arguments:
        nombre (str): Nombre de la categoría.

    Return:
        None
    """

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

    """
    Retorna todas las categorías registradas.

    Arguments:
        None

    Return:
        Iterable[Categoria]: Lista de objetos Categoria.
    """

    session = SessionLocal()
    try:
        return session.query(Categoria).order_by(Categoria.id.asc()).all()
    finally:
        session.close()


def buscar_libros_por_categoria(nombre_categoria: str):
    
    """
    Busca todos los libros que pertenecen a una categoría específica.

    Arguments:
        nombre_categoria (str): Nombre de la categoría.

    Return:
        Iterable[Libro]: Lista de libros dentro de esa categoría.
    """
    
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
