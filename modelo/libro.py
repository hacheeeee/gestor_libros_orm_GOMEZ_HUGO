"""
Módulo: modelo.libro
Define la clase ORM 'Libro' y configura la conexi ón a la base de datos
"""
from pathlib import Path
from sqlalchemy import create_engine , Column , Integer , String , Float
from sqlalchemy.orm import declarative_base , sessionmaker

from pathlib import Path 
from sqlalchemy import create_engine , Column , Integer , String , Float
from sqlalchemy.orm import declarative_base , sessionmaker

# 1) Decalrative Base: clase base para los modelos ORM
Base = declarative_base()

# 2) Ruta de base de datos (fuera del codigo fuente)
DATA_DIR = Path("datos")
DATA_DIR.mkdir(exist_ok=True)
DB_URL = f"sqlite:///{(DATA_DIR / 'libros.db').as_posix()}"


# 3) Motor de base de datos: echo=True muestra el SQL generado por el ORM
engine = create_engine(DB_URL, echo=True, future=True)

# 4) Fbricante de sesiones: cada operacion ORM usa su propia sesión
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

class Libro(Base):
    """
Clase ORM que representa la tabla 'libros '.
- id: clave primaria autoincremental
- titulo : texto no nulo
- autor : texto no nulo
- precio : valor num é rico ( float ) no nulo
"""
    __tablename__ = "Libros"

    id  = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String, nullable=False)
    autor = Column(String, nullable=False)
    precio = Column(Float, nullable=False)

    def __repr__(self):
        return f"<Libro(id={self.id}, titulo='{self.titulo}', autor='{self.autor}', precio={self.precio:.2f})>"
    
# 5) Crear las tablas en la base de datos (si no existen)
Base.metadata.create_all(engine)

from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from pathlib import Path

Base = declarative_base()

DATA_DIR = Path("datos")
DATA_DIR.mkdir(exist_ok=True)
DB_URL = f"sqlite:///{(DATA_DIR / 'libros.db').as_posix()}"

engine = create_engine(DB_URL, echo=True, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)


# nueva clase Categoria

class Categoria(Base):

    """
    Representa una categoría dentro del sistema de libros.

    Crea la tabla 'categorias' en la base de datos y mantiene la relación 
    uno a muchos con la clase Libro.

    Atributos:
        id (int): Identificador único de la categoría.
        nombre (str): Nombre de la categoría.
        libros (list): Lista de libros asociados a esta categoría.

    Return:
        None
    """
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String, unique=True, nullable=False)

    # relación: una categoría tiene muchos libros
    libros = relationship("Libro", back_populates="categoria")

    def __repr__(self):
        return f"<Categoria id={self.id} nombre='{self.nombre}'>"



class Libro(Base):
    """
    Representa un libro en la base de datos.

    Crea la tabla 'libros' y define la relación con la clase Categoria.

    Atributos:
        id (int): Identificador único del libro.
        titulo (str): Título del libro.
        autor (str): Autor del libro.
        precio (float): Precio del libro.
        categoria_id (int): Identificador de la categoría a la que pertenece.
        categoria (Categoria): Objeto de la categoría asociada.

    Return:
        None
    """
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String, nullable=False)
    autor = Column(String, nullable=False)
    precio = Column(Float, nullable=False)

    # relación: un libro pertenece a una categoría
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    categoria = relationship("Categoria", back_populates="libros")

    def __repr__(self):
        return f"<Libro id={self.id} titulo='{self.titulo}' autor='{self.autor}' precio={self.precio:.2f}>"

# Crear las tablas
Base.metadata.create_all(engine)
