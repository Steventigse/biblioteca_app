class Libro:
    
    def __init__(self, titulo, autor, categoria, isbn):
        # Se guarda titulo y autor como una tupla (requisito del ejercicio)
        self.__titulo_autor = (titulo, autor)
        self.__categoria = categoria
        self.__isbn = isbn

    # Getter del titulo
    def get_titulo(self):
        return self.__titulo_autor[0]

    # Getter del autor
    def get_autor(self):
        return self.__titulo_autor[1]

    # Getter de categoria
    def get_categoria(self):
        return self.__categoria

    # Getter de ISBN
    def get_isbn(self):
        return self.__isbn

    # Metodo para mostrar informacion del libro
    def mostrar_info(self):
        print(f"Titulo: {self.get_titulo()}")
        print(f"Autor: {self.get_autor()}")
        print(f"Categoria: {self.get_categoria()}")
        print(f"ISBN: {self.get_isbn()}")