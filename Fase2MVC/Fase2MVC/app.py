# app.py
# Punto de entrada principal de la aplicación.
# Se encarga de configurar la apariencia, crear la ventana raíz
# e instanciar el controlador que orquestará todo.

import customtkinter as ctk
from controller.app_controller import AppController

if __name__ == "__main__":
    # --- 1. Configuración de la Apariencia (Según enunciado) ---
    # Establece el modo de apariencia (System, Light, Dark)
    ctk.set_appearance_mode("System")
    # Establece el tema de color por defecto para los widgets
    ctk.set_default_color_theme("blue")

    # --- 2. Creación de la Ventana Principal ---
    app = ctk.CTk()
    app.title("Registro de Usuarios (CTk + MVC) - Fase 1")
    app.geometry("800x500")

    # --- 3. Arranque del Controlador ---
    # Se crea una instancia del controlador, pasándole la ventana principal.
    # El controlador se encargará de inicializar el modelo y la vista.
    controller = AppController(app)

    # --- 4. Bucle Principal de la Aplicación ---
    # Inicia el bucle de eventos de la interfaz gráfica.
    app.mainloop()