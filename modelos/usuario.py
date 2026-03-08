class Usuario:

    def __init__(self, nombre, id_usuario):
        # Atributos privados
        self.__nombre = nombre
        self.__id_usuario = id_usuario
        self.__libros_prestados = []  # lista requerida por el ejercicio

    # Getter del nombre
    def get_nombre(self):
        return self.__nombre

    # Getter del ID
    def get_id_usuario(self):
        return self.__id_usuario

    # Agregar libro prestado
    def prestar_libro(self, libro):
        self.__libros_prestados.append(libro)

    # Devolver libro
    def devolver_libro(self, isbn):
        for libro in self.__libros_prestados:
            if libro.get_isbn() == isbn:
                self.__libros_prestados.remove(libro)
                return libro
        return None

    # Obtener lista de libros prestados
    def get_libros_prestados(self):
        return self.__libros_prestados