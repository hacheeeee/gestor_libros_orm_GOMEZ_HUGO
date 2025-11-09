"""
Módulo : vista.main
Proporciona una interfaz por consola para probar el controlador .
"""

from controlador import operaciones

def mostrar_menu() -> None:
    while True:
        print("\n--- GESTOR DE LIBROS ( ORM ) ---")
        print("1. Agregar libro ")
        print("2. Listar todos ")
        print("3. Buscar por autor ")
        print("4. Actualizar precio por título ")
        print("5. Eliminar por título ")
        print("6. Agregar categoría")
        print("7. Listar categorías")
        print("8. Buscar libros por categoría")
        print("9. Salir")


        op = input("Seleccione una opción: ")

        if op == "1":
            t = input("Título : ")
            a = input("Autor : ")
            try:
                p = float(input("Precio : "))
                operaciones.agregar(t, a, p)
            except ValueError:
                print("Error: el precio debe ser un número válido.")

        elif op == "2":
            libros = operaciones.listar()
            if libros:
                print("\nID | Título | Autor | Precio")
                print("--------------------------------")
                for x in libros:
                    print(f"{x.id:<2} | {x.titulo:<15} | {x.autor:<12} | ${x.precio:>6.2f}")
            else:
                print("No hay libros registrados.")

        elif op == "3":
            a = input("Autor: ")
            libros = operaciones.buscar_por_autor(a)
            for x in libros:
                print(x)

        elif op == "4":
            t = input("Título: ")
            np = float(input("Nuevo precio: "))
            actulizado = operaciones.actualizar_precio(t, np)
            print ("Actualizado." if actulizado else "No se encontró el Titulo.")
        
        elif op == "5":
            t = input("Título: ")
            n = operaciones.eliminar_por_titulo(t)
            print (f"registros eliminados: {n}")

        elif op == "6":
            nombre = input("Nombre de la categoría: ")
            operaciones.agregar_categoria(nombre)

        elif op == "7":
            categorias = operaciones.listar_categorias()
            if categorias:
                print("\nID | Nombre")
                print("------------")
                for c in categorias:
                    print(f"{c.id:<2} | {c.nombre}")
            else:
                print("No hay categorías registradas.")

        elif op == "8":
            nombre = input("Nombre de la categoría: ")
            libros = operaciones.buscar_libros_por_categoria(nombre)
            if libros:
                print("\nLibros en esa categoría:")
                for l in libros:
                    print(l)
            else:
                print("No se encontraron libros en esa categoría.")

        elif op == "9":
            print("Saliendo del programa...")
            break


        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    mostrar_menu()