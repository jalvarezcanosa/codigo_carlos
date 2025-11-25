# model/usuario_model.py
# Define la lógica de negocio y la gestión de datos de la aplicación.
# Este archivo ahora incluye la lógica para leer y escribir en archivos CSV.
import csv


class Usuario:
    """Representa a un único usuario con sus atributos."""

    def __init__(self, nombre: str, edad: int, genero: str, avatar: str):
        self.nombre = nombre
        self.edad = edad
        self.genero = genero
        self.avatar = avatar


class GestorUsuarios:
    """Gestiona la colección de usuarios y la persistencia en CSV."""

    def __init__(self):
        self._usuarios = []

    def listar(self) -> list[Usuario]:
        return list(self._usuarios)

    def añadir(self, usuario: Usuario):
        self._usuarios.append(usuario)

    # --- INICIO DEL CÓDIGO FALTANTE ---
    # Estos son los dos métodos que necesita el controlador de la Fase 3
    # y que causaban el AttributeError.

    def guardar_csv(self, ruta: str = "usuarios.csv"):
        """
        Guarda la lista de usuarios en un archivo CSV.
        """
        try:
            with open(ruta, 'w', newline='', encoding='utf-8') as f:
                escritor = csv.writer(f)
                escritor.writerow(['nombre', 'edad', 'genero', 'avatar'])  # Escribir la cabecera
                for usuario in self._usuarios:
                    escritor.writerow([usuario.nombre, usuario.edad, usuario.genero, usuario.avatar])
        except IOError as e:
            print(f"Error al guardar el archivo CSV: {e}")

    def cargar_csv(self, ruta: str = "usuarios.csv"):
        """
        Carga los usuarios desde un archivo CSV. Limpia la lista actual.
        """
        try:
            with open(ruta, 'r', encoding='utf-8') as f:
                lector = csv.reader(f)
                next(lector, None)  # Omitir la cabecera
                self._usuarios.clear()  # Limpiar la lista actual

                for i, fila in enumerate(lector):
                    try:
                        if len(fila) == 4:
                            nombre, edad_str, genero, avatar = fila
                            usuario = Usuario(nombre=nombre, edad=int(edad_str), genero=genero, avatar=avatar)
                            self.añadir(usuario)
                        else:
                            print(f"Advertencia: La fila {i + 2} del CSV está corrupta y será ignorada.")
                    except ValueError:
                        print(f"Advertencia: La fila {i + 2} del CSV tiene una edad inválida y será ignorada.")

        except FileNotFoundError:
            print("Archivo 'usuarios.csv' no encontrado. Se iniciará con una lista vacía.")
        except Exception as e:
            print(f"Error al cargar el archivo CSV: {e}")
    # --- FIN DEL CÓDIGO FALTANTE ---