from modelos.libro import Libro
from modelos.usuario import Usuario


class BibliotecaServicio:

    def __init__(self):
        # Diccionario requerido: ISBN -> Libro
        self.libros = {}

        # Diccionario para usuarios
        self.usuarios = {}

        # Set para IDs únicos
        self.ids_usuarios = set()

    # =============================
    # Agregar libro
    # =============================
    def agregar_libro(self, titulo, autor, categoria, isbn):

        if isbn in self.libros:
            print("El libro ya existe.")
            return

        libro = Libro(titulo, autor, categoria, isbn)
        self.libros[isbn] = libro
        print("Libro agregado correctamente.")

    # =============================
    # Quitar libro
    # =============================
    def quitar_libro(self, isbn):

        if isbn in self.libros:
            del self.libros[isbn]
            print("Libro eliminado.")
        else:
            print("Libro no encontrado.")

    # =============================
    # Registrar usuario
    # =============================
    def registrar_usuario(self, nombre, id_usuario):

        if id_usuario in self.ids_usuarios:
            print("El usuario ya existe.")
            return

        usuario = Usuario(nombre, id_usuario)

        self.usuarios[id_usuario] = usuario
        self.ids_usuarios.add(id_usuario)

        print("Usuario registrado correctamente.")

    # =============================
    # Dar de baja usuario
    # =============================
    def eliminar_usuario(self, id_usuario):

        if id_usuario in self.usuarios:
            del self.usuarios[id_usuario]
            self.ids_usuarios.remove(id_usuario)
            print("Usuario eliminado.")
        else:
            print("Usuario no encontrado.")

    # =============================
    # Prestar libro
    # =============================
    def prestar_libro(self, isbn, id_usuario):

        if isbn not in self.libros:
            print("Libro no disponible.")
            return

        if id_usuario not in self.usuarios:
            print("Usuario no encontrado.")
            return

        libro = self.libros.pop(isbn)
        usuario = self.usuarios[id_usuario]

        usuario.prestar_libro(libro)

        print("Libro prestado correctamente.")

    # =============================
    # Devolver libro
    # =============================
    def devolver_libro(self, isbn, id_usuario):

        if id_usuario not in self.usuarios:
            print("Usuario no encontrado.")
            return

        usuario = self.usuarios[id_usuario]

        libro = usuario.devolver_libro(isbn)

        if libro:
            self.libros[isbn] = libro
            print("Libro devuelto correctamente.")
        else:
            print("Ese usuario no tiene ese libro.")

    # =============================
    # Buscar por titulo
    # =============================
    def buscar_por_titulo(self, titulo):

        for libro in self.libros.values():

            if libro.get_titulo().lower() == titulo.lower():
                libro.mostrar_info()

    # =============================
    # Buscar por autor
    # =============================
    def buscar_por_autor(self, autor):

        for libro in self.libros.values():

            if libro.get_autor().lower() == autor.lower():
                libro.mostrar_info()

    # =============================
    # Buscar por categoria
    # =============================
    def buscar_por_categoria(self, categoria):

        for libro in self.libros.values():

            if libro.get_categoria().lower() == categoria.lower():
                libro.mostrar_info()

    # =============================
    # Listar libros de usuario
    # =============================
    def listar_libros_usuario(self, id_usuario):

        if id_usuario not in self.usuarios:
            print("Usuario no encontrado.")
            return

        usuario = self.usuarios[id_usuario]

        libros = usuario.get_libros_prestados()

        if not libros:
            print("No tiene libros prestados.")
            return

        for libro in libros:
            libro.mostrar_info()