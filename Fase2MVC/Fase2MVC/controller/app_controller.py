from pathlib import Path
from PIL import Image
from tkinter import messagebox
import customtkinter  as ctk
# --- FIN CAMBIOS FASE 2 ---

from model.usuario_model import GestorUsuarios, Usuario
from view.main_view import MainView, AddUserView


class AppController:
    """Controlador principal de la aplicación."""

    def __init__(self, master):
        self.master = master
        self.model = GestorUsuarios()
        self.view = MainView(master)

        # --- INICIO CAMBIOS FASE 2 ---
        # 1. Definir la ruta base para acceder a los assets de forma robusta
        self.BASE_DIR = Path(__file__).resolve().parent.parent
        self.ASSETS_PATH = self.BASE_DIR / "assets"

        # 2. Diccionario para conservar las referencias a las imágenes
        # Esto es CRUCIAL para evitar que el recolector de basura de Python
        # elimine las imágenes y no se muestren en la UI.
        self.avatar_images = {}
        # --- FIN CAMBIOS FASE 2 ---

        # Conectar los Callbacks
        self.view.boton_salir.configure(command=self.salir)
        # Conectamos el nuevo botón "Añadir" a su método manejador
        self.view.boton_añadir.configure(command=self.abrir_ventana_añadir)

        self.refrescar_lista_usuarios()
    def actualizar_avatar_preview(self, add_view: AddUserView, avatar_filename: str):
        """
        Carga la imagen del avatar seleccionado en la ventana AddUserView
        y la muestra en su label de imagen.
        """
        ctk_image = ""

        # Reutilizamos la caché de imágenes que ya tienes
        if avatar_filename in self.avatar_images:
            ctk_image = self.avatar_images[avatar_filename]
        else:
            try:
                ruta_imagen = self.ASSETS_PATH / avatar_filename
                pil_image = Image.open(ruta_imagen)
                ctk_image = ctk.CTkImage(light_image=pil_image, size=(96, 96))
                self.avatar_images[avatar_filename] = ctk_image
            except FileNotFoundError:
                print(f"Advertencia: No se encontró el archivo de imagen: {ruta_imagen}")
            except Exception as e:
                print(f"Error al cargar la imagen del avatar en AddUserView: {e}")

        # Decirle a la vista que actualice la imagen
        add_view.set_avatar_image(ctk_image)


    def abrir_ventana_añadir(self):
        """Abre la ventana modal para añadir un nuevo usuario."""
        add_view = AddUserView(self.master)
        # Conectamos el botón "Guardar" de la ventana modal a un método
        # que procesará los datos, pasando la propia ventana como argumento.

        add_view.guardar_button.configure(command=lambda: self.añadir_usuario(add_view))
        add_view.set_on_avatar_change(
            lambda avatar_filename: self.actualizar_avatar_preview(add_view, avatar_filename)
        )

        # Mostrar la imagen inicial según el valor por defecto de avatar_var
        self.actualizar_avatar_preview(add_view, add_view.avatar_var.get())
    def añadir_usuario(self, add_view):
        """
        Obtiene los datos de la ventana modal, los valida, crea un nuevo
        usuario en el modelo y actualiza la vista principal.
        """
        # 1. Obtener datos de la vista modal
        datos = add_view.get_data()
        nombre = datos["nombre"].strip()
        edad_str = datos["edad"].strip()

        # 2. Validación de datos
        if not nombre:
            messagebox.showerror("Error de validación", "El nombre no puede estar vacío.")
            return

        try:
            edad = int(edad_str)
            if not (0 <= edad <= 120):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error de validación", "La edad debe ser un número entre 0 y 120.")
            return

        # 3. Si la validación es correcta, crear el objeto Usuario
        nuevo_usuario = Usuario(
            nombre=nombre,
            edad=edad,
            genero=datos["genero"],
            avatar=datos["avatar"]
        )

        # 4. Añadir al modelo y refrescar la vista
        self.model.añadir(nuevo_usuario)
        self.refrescar_lista_usuarios()

        # 5. Cerrar la ventana modal
        add_view.window.destroy()

    def refrescar_lista_usuarios(self):
        usuarios = self.model.listar()
        self.view.actualizar_lista_usuarios(usuarios, self.seleccionar_usuario)
        # Limpiamos los detalles si la lista está vacía
        if not usuarios:
            self.view.mostrar_detalles_usuario(None)

    def seleccionar_usuario(self, indice: int):
        usuarios = self.model.listar()
        if 0 <= indice < len(usuarios):
            usuario_seleccionado = usuarios[indice]

            # --- Lógica de carga de imagen del avatar ---
            avatar_filename = usuario_seleccionado.avatar
            ctk_image = ""  # Por defecto no hay imagen

            # Comprobamos si la imagen ya está en nuestra "caché"
            if avatar_filename in self.avatar_images:
                ctk_image = self.avatar_images[avatar_filename]
            else:
                # Si no está, intentamos cargarla desde el archivo
                try:
                    ruta_imagen = self.ASSETS_PATH / avatar_filename
                    pil_image = Image.open(ruta_imagen)

                    # Creamos el objeto CTkImage y lo guardamos en el diccionario
                    ctk_image = ctk.CTkImage(light_image=pil_image, size=(96, 96))
                    self.avatar_images[avatar_filename] = ctk_image
                except FileNotFoundError:
                    print(f"Advertencia: No se encontró el archivo de imagen: {ruta_imagen}")
                except Exception as e:
                    print(f"Error al cargar la imagen: {e}")

            # Le decimos a la vista que muestre los detalles y la imagen cargada
            self.view.mostrar_detalles_usuario(usuario_seleccionado, ctk_image)
    def salir(self):
        self.master.quit()
        self.master.destroy()