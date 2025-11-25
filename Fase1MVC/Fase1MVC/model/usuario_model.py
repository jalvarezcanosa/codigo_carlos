# model/usuario_model.py
# Define la lógica de negocio y la gestión de datos de la aplicación.
# Es independiente de la interfaz gráfica (no importa customtkinter).

class Usuario:
    """
    Representa a un único usuario con sus atributos.
    Es una estructura de datos simple (un DTO o Data Transfer Object).
    """
    def __init__(self, nombre: str, edad: int, genero: str, avatar: str):
        self.nombre = nombre
        self.edad = edad
        self.genero = genero
        self.avatar = avatar  # En fases futuras, será la ruta a la imagen

class GestorUsuarios:
    """
    Gestiona la colección de usuarios. Contiene toda la lógica
    para manipular los datos (añadir, eliminar, listar, etc.).
    """
    def __init__(self):
        """Inicializa el gestor con una lista vacía de usuarios."""
        self._usuarios = []
        # Para la Fase 1, cargamos datos de ejemplo para probar la UI
        self._cargar_datos_de_ejemplo()

    def _cargar_datos_de_ejemplo(self):
        """Método privado para poblar la lista con datos iniciales. En la siguiente fase se descartará"""
        self.añadir(Usuario("Ana García", 28, "Femenino", "avatar1.png"))
        self.añadir(Usuario("Luis Pérez", 34, "Masculino", "avatar2.png"))
        self.añadir(Usuario("Sofía Romero", 45, "Femenino", "avatar3.png"))

    def listar(self):
        """
        Devuelve una copia de la lista de usuarios.
        Se devuelve una copia para evitar modificaciones externas no controladas.
        """
        return list(self._usuarios)

    def añadir(self, usuario: Usuario):
        """Añade un nuevo usuario a la lista."""
        # En fases futuras, aquí irían validaciones de negocio.
        self._usuarios.append(usuario)

    # Métodos para eliminar, actualizar, guardar y cargar se añadirán en fases posteriores.