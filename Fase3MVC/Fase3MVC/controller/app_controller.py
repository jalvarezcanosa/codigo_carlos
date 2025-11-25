from pathlib import Path
from PIL import Image
from tkinter import messagebox
import customtkinter as ctk

from model.usuario_model import GestorUsuarios, Usuario
from view.main_view import MainView, AddUserView


class AppController:
    def __init__(self, master):
        self.master = master
        self.model = GestorUsuarios()
        self.view = MainView(master)

        self.BASE_DIR = Path(__file__).resolve().parent.parent
        self.ASSETS_PATH = self.BASE_DIR / "assets"
        self.avatar_images = {}

        # --- INICIO CAMBIOS FASE 3: CONECTAR MENÚS Y CARGA INICIAL ---
        # Conectar los comandos del menú a los métodos del controlador
        self.view.menu_archivo.add_command(label="Cargar", command=self.cargar_usuarios)
        self.view.menu_archivo.add_command(label="Guardar", command=self.guardar_usuarios)
        self.view.menu_archivo.add_separator()
        self.view.menu_archivo.add_command(label="Salir", command=self.salir)

        self.view.menu_ayuda.add_command(label="Acerca de", command=self.mostrar_acerca_de)

        # Conectar botones existentes
        self.view.boton_salir.configure(command=self.salir)
        self.view.boton_añadir.configure(command=self.abrir_ventana_añadir)

        # Cargar datos automáticamente al iniciar la aplicación
        self.cargar_usuarios(inicio=True)
        # --- FIN CAMBIOS FASE 3 ---

    # --- INICIO NUEVOS MÉTODOS FASE 3 ---
    def guardar_usuarios(self):
        """Llama al modelo para guardar los usuarios y muestra confirmación."""
        self.model.guardar_csv()
        messagebox.showinfo("Guardado", "Los usuarios han sido guardados en usuarios.csv")

    def cargar_usuarios(self, inicio=False):
        """Llama al modelo para cargar usuarios, refresca la vista y muestra confirmación."""
        self.model.cargar_csv()
        self.refrescar_lista_usuarios()
        if not inicio:  # Solo muestra el mensaje si no es la carga inicial automática
            messagebox.showinfo("Cargado", "Los usuarios han sido cargados desde usuarios.csv")

    def mostrar_acerca_de(self):
        """Muestra una ventana con información sobre la aplicación."""
        messagebox.showinfo(
            "Acerca de",
            "Aplicación de Registro de Usuarios (Fase 3)\n\n"
            "Desarrollado con CustomTkinter y arquitectura MVC."
        )

    # --- FIN NUEVOS MÉTODOS FASE 3 ---

    def actualizar_avatar_preview(self, add_view: AddUserView, avatar_filename: str):
        ctk_image = ""
        if avatar_filename in self.avatar_images:
            ctk_image = self.avatar_images[avatar_filename]
        else:
            try:
                ruta_imagen = self.ASSETS_PATH / avatar_filename
                pil_image = Image.open(ruta_imagen)
                ctk_image = ctk.CTkImage(light_image=pil_image, size=(96, 96))
                self.avatar_images[avatar_filename] = ctk_image
            except Exception as e:
                print(f"Error al cargar la imagen del avatar en AddUserView: {e}")
        add_view.set_avatar_image(ctk_image)

    def abrir_ventana_añadir(self):
        add_view = AddUserView(self.master)
        add_view.guardar_button.configure(command=lambda: self.añadir_usuario(add_view))
        add_view.set_on_avatar_change(
            lambda avatar_filename: self.actualizar_avatar_preview(add_view, avatar_filename)
        )
        self.actualizar_avatar_preview(add_view, add_view.avatar_var.get())

    def añadir_usuario(self, add_view):
        datos = add_view.get_data()
        nombre = datos["nombre"].strip()
        edad_str = datos["edad"].strip()

        if not nombre:
            messagebox.showerror("Error de validación", "El nombre no puede estar vacío.")
            return
        try:
            edad = int(edad_str)
            if not (0 <= edad <= 120): raise ValueError
        except ValueError:
            messagebox.showerror("Error de validación", "La edad debe ser un número entre 0 y 120.")
            return

        nuevo_usuario = Usuario(nombre=nombre, edad=edad, genero=datos["genero"], avatar=datos["avatar"])
        self.model.añadir(nuevo_usuario)
        self.refrescar_lista_usuarios()
        add_view.window.destroy()

    def refrescar_lista_usuarios(self):
        usuarios = self.model.listar()
        self.view.actualizar_lista_usuarios(usuarios, self.seleccionar_usuario)
        if not usuarios:
            self.view.mostrar_detalles_usuario(None)

    def seleccionar_usuario(self, indice: int):
        usuarios = self.model.listar()
        if 0 <= indice < len(usuarios):
            usuario_seleccionado = usuarios[indice]
            avatar_filename = usuario_seleccionado.avatar
            ctk_image = ""
            if avatar_filename in self.avatar_images:
                ctk_image = self.avatar_images[avatar_filename]
            else:
                try:
                    ruta_imagen = self.ASSETS_PATH / avatar_filename
                    pil_image = Image.open(ruta_imagen)
                    ctk_image = ctk.CTkImage(light_image=pil_image, size=(96, 96))
                    self.avatar_images[avatar_filename] = ctk_image
                except Exception as e:
                    print(f"Error al cargar la imagen: {e}")
            self.view.mostrar_detalles_usuario(usuario_seleccionado, ctk_image)

    def salir(self):
        self.master.quit()
        self.master.destroy()