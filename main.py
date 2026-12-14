
from database.conexion import Conexion
from views.ventana_principal import VentanaPrincipal


def iniciar_sistema():
    try:
        # Inicializar la conexión y verificar la base de datos.
        db = Conexion()
        conexion = db.conectar()
        conexion.close()

        print("Conexión con SQLite exitosa.")

        # Abrir la ventana principal.
        aplicacion = VentanaPrincipal()
        aplicacion.mainloop()

    except Exception as e:
        print("Error al iniciar el sistema:", e)


if __name__ == "__main__":
    iniciar_sistema()
