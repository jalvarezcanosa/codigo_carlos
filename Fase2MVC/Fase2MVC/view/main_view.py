# view/main_view.py
# Define la interfaz de usuario (UI) de la aplicación.

import customtkinter as ctk


class AddUserView:
    """
    Clase para la ventana emergente (modal) de añadir un nuevo usuario.
    Hereda de CTkToplevel para ser una ventana hija.
    """

    def __init__(self, master):
        self.window = ctk.CTkToplevel(master)
        self.window.title("Añadir Nuevo Usuario")
        self.window.geometry("300x500")

        # --- Hacemos la ventana modal ---
        # El método grab_set() asegura que la interacción del usuario se limite
        # a esta ventana hasta que se cierre.
        self.window.grab_set()

        self.on_avatar_change = None
        # --- Widgets de la ventana modal ---
        self.nombre_label = ctk.CTkLabel(self.window, text="Nombre:")
        self.nombre_label.pack(pady=5)
        self.nombre_entry = ctk.CTkEntry(self.window, width=200)
        self.nombre_entry.pack(pady=5)

        self.edad_label = ctk.CTkLabel(self.window, text="Edad:")
        self.edad_label.pack(pady=5)
        self.edad_entry = ctk.CTkEntry(self.window, width=200)
        self.edad_entry.pack(pady=5)

        self.genero_label = ctk.CTkLabel(self.window, text="Género:")
        self.genero_label.pack(pady=5)
        self.genero_var = ctk.StringVar(value="Otro")
        ctk.CTkRadioButton(self.window, text="Masculino", variable=self.genero_var, value="Masculino").pack(anchor="w",
                                                                                                     padx=50)
        ctk.CTkRadioButton(self.window, text="Femenino", variable=self.genero_var, value="Femenino").pack(anchor="w", padx=50)
        ctk.CTkRadioButton(self.window, text="Otro", variable=self.genero_var, value="Otro").pack(anchor="w", padx=50)

        self.avatar_label = ctk.CTkLabel(self.window, text="Avatar:")
        self.avatar_label.pack(pady=5)
        self.avatar_var = ctk.StringVar(value="avatar1.png")
        #self.avatar_image = ctk.CTkImage(None)
        avatar_frame = ctk.CTkFrame(self.window)
        avatar_frame.pack(pady=5, padx=10, fill="x")
        left_frame = ctk.CTkFrame(avatar_frame)
        left_frame.pack(side="left", padx=10, pady=10)
        self.avatar_label_image = ctk.CTkLabel(avatar_frame, text="",height=96)
        self.avatar_label_image.pack(side="right", padx=20)

        ctk.CTkRadioButton(left_frame, text="Avatar 1", variable=self.avatar_var, value="avatar1.png",command= self._avatar_changed).pack(anchor="w",
                                                                                                      )
        ctk.CTkRadioButton(left_frame, text="Avatar 2", variable=self.avatar_var, value="avatar2.png",command= self._avatar_changed).pack(anchor="w")

        ctk.CTkRadioButton(left_frame, text="Avatar 3", variable=self.avatar_var, value="avatar3.png",command= self._avatar_changed).pack(anchor="w")

        # Botones de acción. Sus comandos serán asignados por el controlador.
        self.guardar_button = ctk.CTkButton(self.window, text="Guardar")
        self.guardar_button.pack(pady=10)

        self.cancelar_button = ctk.CTkButton(self.window, text="Cancelar", command=self.window.destroy)
        self.cancelar_button.pack(pady=5)

    def get_data(self):
        """Devuelve los datos introducidos en los widgets como un diccionario."""
        return {
            "nombre": self.nombre_entry.get(),
            "edad": self.edad_entry.get(),
            "genero": self.genero_var.get(),
            "avatar": self.avatar_var.get()
        }
    def _avatar_changed(self):
        """Se llama cuando se cambia el radio button de avatar."""
        if self.on_avatar_change is not None:
            # Avisamos al controlador pasando el nombre del archivo seleccionado
            self.on_avatar_change(self.avatar_var.get())

    def set_on_avatar_change(self, callback):
        """Permite al controlador registrar un callback cuando cambia el avatar."""
        self.on_avatar_change = callback

    def set_avatar_image(self, ctk_image):
        """Actualiza la imagen mostrada en el label de avatar."""
        self.avatar_label_image.configure(image=ctk_image)



class MainView:
    """Clase que representa la ventana principal de la aplicación."""

    def __init__(self, master):
        self.frame = ctk.CTkFrame(master)
        self.frame.pack(padx=20, pady=20, fill="both", expand=True)
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=2)
        self.frame.grid_rowconfigure(0, weight=1)

        # --- Panel Izquierdo: Lista de Usuarios ---
        self.frame_lista = ctk.CTkFrame(self.frame)
        self.frame_lista.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        ctk.CTkLabel(self.frame_lista, text="Usuarios", font=("Arial", 16)).pack(pady=10)
        self.lista_usuarios_scrollable = ctk.CTkScrollableFrame(self.frame_lista)
        self.lista_usuarios_scrollable.pack(fill="both", expand=True, padx=10, pady=10)

        # --- Panel Derecho: Previsualización de Detalles ---
        self.frame_detalles = ctk.CTkFrame(self.frame)
        self.frame_detalles.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.frame_detalles.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(self.frame_detalles, text="Detalles del Usuario", font=("Arial", 16)).grid(row=0, column=0,
                                                                                                pady=10, padx=20,
                                                                                                sticky="w")

        # --- INICIO CAMBIOS FASE 2 ---
        # Añadimos un Label para mostrar la imagen del avatar
        self.avatar_image_label = ctk.CTkLabel(self.frame_detalles, text="", height=120)  # Vacío al inicio
        self.avatar_image_label.grid(row=1, column=0, pady=10, padx=20)
        # --- FIN CAMBIOS FASE 2 ---

        self.label_nombre = ctk.CTkLabel(self.frame_detalles, text="Nombre: -", font=("Arial", 12))
        self.label_nombre.grid(row=2, column=0, pady=5, padx=20, sticky="w")
        self.label_edad = ctk.CTkLabel(self.frame_detalles, text="Edad: -", font=("Arial", 12))
        self.label_edad.grid(row=3, column=0, pady=5, padx=20, sticky="w")
        self.label_genero = ctk.CTkLabel(self.frame_detalles, text="Género: -", font=("Arial", 12))
        self.label_genero.grid(row=4, column=0, pady=5, padx=20, sticky="w")

        # --- Botonera Inferior ---
        self.frame_botones = ctk.CTkFrame(self.frame)
        self.frame_botones.grid(row=1, column=0, columnspan=2, pady=10, padx=10, sticky="ew")

        # --- INICIO CAMBIOS FASE 2 ---
        # Añadimos el botón de "Añadir"
        self.boton_añadir = ctk.CTkButton(self.frame_botones, text="Añadir Usuario")
        self.boton_añadir.pack(side="left", padx=10, pady=10)
        # --- FIN CAMBIOS FASE 2 ---

        self.boton_salir = ctk.CTkButton(self.frame_botones, text="Salir")
        self.boton_salir.pack(side="right", padx=10, pady=10)

    def actualizar_lista_usuarios(self, usuarios, on_seleccionar_callback):
        for widget in self.lista_usuarios_scrollable.winfo_children():
            widget.destroy()
        for i, usuario in enumerate(usuarios):
            btn = ctk.CTkButton(self.lista_usuarios_scrollable, text=usuario.nombre,
                                command=lambda idx=i: on_seleccionar_callback(idx))
            btn.pack(fill="x", padx=5, pady=2)

    def mostrar_detalles_usuario(self, usuario, ctk_image=""):
        """
        Actualiza el panel de detalles. Ahora también acepta un objeto CTkImage.
        """
        if usuario:
            self.label_nombre.configure(text=f"Nombre: {usuario.nombre}")
            self.label_edad.configure(text=f"Edad: {usuario.edad}")
            self.label_genero.configure(text=f"Género: {usuario.genero}")
            # Muestra la imagen si se proporciona
            self.avatar_image_label.configure(image=ctk_image)
        else:
            self.label_nombre.configure(text="Nombre: -")
            self.label_edad.configure(text="Edad: -")
            self.label_genero.configure(text="Género: -")
            self.avatar_image_label.configure(image="")