# view/main_view.py
# Define la interfaz de usuario (UI) de la aplicación.
# Contiene todos los widgets y su disposición, pero no la lógica de negocio.

import customtkinter as ctk


class MainView:
    """
    Clase que representa la ventana principal de la aplicación.
    """

    def __init__(self, master):
        """
        Inicializa la vista principal.
        master: La ventana raíz de la aplicación (ctk.CTk).
        """
        # --- Configuración del Frame Principal ---
        self.frame = ctk.CTkFrame(master)
        self.frame.pack(padx=20, pady=20, fill="both", expand=True)

        # --- Layout de la Vista (Grid de 2 columnas) ---
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=2)
        self.frame.grid_rowconfigure(0, weight=1)

        # --- Panel Izquierdo: Lista de Usuarios ---
        self.frame_lista = ctk.CTkFrame(self.frame)
        self.frame_lista.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        ctk.CTkLabel(self.frame_lista, text="Usuarios", font=("Arial", 16)).pack(pady=10)

        self.lista_usuarios_scrollable = ctk.CTkScrollableFrame(self.frame_lista)
        self.lista_usuarios_scrollable.pack(fill="both", expand=True, padx=10, pady=10)

        # --- Panel Derecho: Previsualización de Detalles (CORREGIDO) ---
        self.frame_detalles = ctk.CTkFrame(self.frame)
        self.frame_detalles.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")



        # 1. Configurar la cuadrícula interna del panel de detalles
        # Hacemos que la columna 0 se expanda para llenar el espacio
        self.frame_detalles.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(self.frame_detalles, text="Detalles del Usuario", font=("Arial", 16)).grid(
            row=0, column=0, pady=10, padx=20, sticky="w"
        )

        # 2. Usamos 'sticky="w"' (west/oeste) para alinear el texto a la izquierda
        self.label_nombre = ctk.CTkLabel(self.frame_detalles, text="Nombre: -", font=("Arial", 12))
        self.label_nombre.grid(row=1, column=0, pady=5, padx=20, sticky="w")

        self.label_edad = ctk.CTkLabel(self.frame_detalles, text="Edad: -", font=("Arial", 12))
        self.label_edad.grid(row=2, column=0, pady=5, padx=20, sticky="w")

        self.label_genero = ctk.CTkLabel(self.frame_detalles, text="Género: -", font=("Arial", 12))
        self.label_genero.grid(row=3, column=0, pady=5, padx=20, sticky="w")

        self.label_avatar = ctk.CTkLabel(self.frame_detalles, text="Avatar: -", font=("Arial", 12))
        self.label_avatar.grid(row=4, column=0, pady=5, padx=20, sticky="w")


        # --- Botonera Inferior ---
        self.frame_botones = ctk.CTkFrame(self.frame)
        self.frame_botones.grid(row=1, column=0, columnspan=2, pady=10, padx=10, sticky="ew")

        self.boton_salir = ctk.CTkButton(self.frame_botones, text="Salir")
        self.boton_salir.pack(side="right", padx=10, pady=10)

    def actualizar_lista_usuarios(self, usuarios, on_seleccionar_callback):
        """
        Limpia y rellena la lista de usuarios en la UI.
        """
        for widget in self.lista_usuarios_scrollable.winfo_children():
            widget.destroy()
        #En este bucle asociamos a cada botón de la lista un identificador único y lo conectamos
        #con un callback (lo recoge de la función actualizar_lista_usuarios) que definirá la acción
        # que se ejecutará al pulsar cada botón
        for i, usuario in enumerate(usuarios):
            btn = ctk.CTkButton(
                self.lista_usuarios_scrollable,
                text=usuario.nombre,
                command=lambda idx=i: on_seleccionar_callback(idx)
            )
            btn.pack(fill="x", padx=5, pady=2)

    def mostrar_detalles_usuario(self, usuario):
        """
        Actualiza el panel de detalles con la información de un usuario.
        """
        if usuario:
            self.label_nombre.configure(text=f"Nombre: {usuario.nombre}")
            self.label_edad.configure(text=f"Edad: {usuario.edad}")
            self.label_genero.configure(text=f"Género: {usuario.genero}")
            self.label_avatar.configure(text=f"Avatar: {usuario.avatar}")
        else:
            self.label_nombre.configure(text="Nombre: -")
            self.label_edad.configure(text="Edad: -")
            self.label_genero.configure(text="Género: -")
            self.label_avatar.configure(text="Avatar: -")