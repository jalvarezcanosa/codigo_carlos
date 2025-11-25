# model/usuario_model.py
# Define la lógica de negocio y la gestión de datos de la aplicación.
# Es independiente de la interfaz gráfica (no importa customtkinter).

class Usuario:
    """Representa a un único usuario con sus atributos."""
    def __init__(self, nombre: str, edad: int, genero: str, avatar: str):
        self.nombre = nombre
        self.edad = edad
        self.genero = genero
        self.avatar = avatar

class GestorUsuarios:
    """Gestiona la colección de usuarios."""
    def __init__(self):
        """
        Inicializa el gestor con una lista vacía de usuarios.
        Hemos eliminado los datos de ejemplo para que la app inicie limpia.
        """
        self._usuarios = []

    def listar(self) -> list[Usuario]:
        """Devuelve una copia de la lista de usuarios."""
        return list(self._usuarios)

    def añadir(self, usuario: Usuario):
        """
        Añade un nuevo usuario a la lista.
        La validación de datos se realiza en el controlador antes de llamar a este método.
        """
        self._usuarios.append(usuario)