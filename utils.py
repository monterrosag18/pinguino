import os

# funciones auxiliares que no use al final pero las dejo por si acaso

def limpiar_pantalla():
    # cls para windows, clear para linux/mac
    os.system("cls" if os.name == "nt" else "clear")

def separador():
    # imprime una linea de guiones
    print("-" * 40)
