# controller/app_controller.py
# Actúa como intermediario entre la Vista (UI) y el Modelo (datos).
# Contiene la lógica de la aplicación que responde a los eventos del usuario.

from model.usuario_model import GestorUsuarios
from view.main_view import MainView


class AppController:
    """
    Controlador principal de la aplicación.
    Orquesta las interacciones entre el modelo y la vista.
    """

    def __init__(self, master):
        """
        Inicializa el controlador.
        master: La ventana raíz de la aplicación (ctk.CTk).
        """
        self.master = master
        # --- 1. Crear instancias del Modelo y la Vista ---
        self.model = GestorUsuarios()
        self.view = MainView(master)

        # --- 2. Conectar los Callbacks (eventos de la vista a métodos del controlador) ---
        # Conecta el botón 'Salir' de la vista al método 'salir' de este controlador.
        self.view.boton_salir.configure(command=self.salir)

        # --- 3. Carga Inicial de Datos ---
        # Carga los usuarios del modelo en la vista por primera vez.
        self.refrescar_lista_usuarios()

    def refrescar_lista_usuarios(self):

        usuarios = self.model.listar()
        # Pasamos el callback seleccionar_usuario a actualizar_lista_usuarios de main_view
        self.view.actualizar_lista_usuarios(usuarios, self.seleccionar_usuario)

    def seleccionar_usuario(self, indice: int):

        usuarios = self.model.listar()


        if 0 <= indice < len(usuarios):
            usuario_seleccionado = usuarios[indice]
            # 3. Le dice a la vista que muestre los detalles de ese usuario.
            self.view.mostrar_detalles_usuario(usuario_seleccionado)

    def salir(self):
        """Cierra la aplicación."""
        self.master.quit()
        self.master.destroy()

# Los métodos para añadir, editar, eliminar, guardar, etc., se implementarán aquí
# en las fases siguientes, siguiendo el mismo patrón de comunicación.