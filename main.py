from servicios.biblioteca_servicio import BibliotecaServicio


def mostrar_menu():
    print("\n===== Biblioteca Digital =====")
    print("1. Agregar libro")
    print("2. Quitar libro")
    print("3. Registrar usuario")
    print("4. Eliminar usuario")
    print("5. Prestar libro")
    print("6. Devolver libro")
    print("7. Buscar libro por titulo")
    print("8. Buscar libro por autor")
    print("9. Buscar libro por categoria")
    print("10. Listar libros de un usuario")
    print("0. Salir")


def main():

    biblioteca = BibliotecaServicio()

    while True:

        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            titulo = input("Titulo: ")
            autor = input("Autor: ")
            categoria = input("Categoria: ")
            isbn = input("ISBN: ")

            biblioteca.agregar_libro(titulo, autor, categoria, isbn)

        elif opcion == "2":

            isbn = input("ISBN del libro: ")
            biblioteca.quitar_libro(isbn)

        elif opcion == "3":

            nombre = input("Nombre del usuario: ")
            id_usuario = input("ID del usuario: ")

            biblioteca.registrar_usuario(nombre, id_usuario)

        elif opcion == "4":

            id_usuario = input("ID del usuario: ")
            biblioteca.eliminar_usuario(id_usuario)

        elif opcion == "5":

            isbn = input("ISBN del libro: ")
            id_usuario = input("ID del usuario: ")

            biblioteca.prestar_libro(isbn, id_usuario)

        elif opcion == "6":

            isbn = input("ISBN del libro: ")
            id_usuario = input("ID del usuario: ")

            biblioteca.devolver_libro(isbn, id_usuario)

        elif opcion == "7":

            titulo = input("Titulo del libro: ")
            biblioteca.buscar_por_titulo(titulo)

        elif opcion == "8":

            autor = input("Autor del libro: ")
            biblioteca.buscar_por_autor(autor)

        elif opcion == "9":

            categoria = input("Categoria: ")
            biblioteca.buscar_por_categoria(categoria)

        elif opcion == "10":

            id_usuario = input("ID del usuario: ")
            biblioteca.listar_libros_usuario(id_usuario)

        elif opcion == "0":

            print("Saliendo del sistema...")
            break

        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()