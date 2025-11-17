from game import jugar_preguntas
from crud import (
    crud_arte_musica, crud_ingles, crud_python, crud_cultura
)
from auth import registrar_usuario
from certificados import mostrar_certificados, contar_certificados

# menu para el jugador normal
def menu_jugador(user_actual):
    seguir = True
    while seguir:
        print(f"\n--- MENU JUGADOR ({user_actual}) ---")
        print("1) Jugar Ingles")
        print("2) Jugar Python")
        print("3) Jugar Cultura General")
        print("4) Jugar Arte y Musica")
        print("5) Ver mis Certificaciones")
        print("6) Crear otra cuenta")
        print("0) Salir")
        
        opc = input("Elige una opcion: ").strip()

        if opc == "1":
            jugar_preguntas("ingles", user_actual)
        elif opc == "2":
            jugar_preguntas("python", user_actual)
        elif opc == "3":
            jugar_preguntas("cultura", user_actual)
        elif opc == "4":
            jugar_preguntas("arte_musica", user_actual)
        elif opc == "5":
            mostrar_certificados(user_actual)
        elif opc == "6":
            registrar_usuario()
        elif opc == "0":
            print("Hasta pronto!")
            seguir = False
        else:
            print("Opcion invalida.")

# menu para el administrador
def menu_admin():
    seguir = True
    while seguir:
        print("\n--- PANEL ADMIN ---")
        print("1) Gestionar Ingles")
        print("2) Gestionar Python")
        print("3) Gestionar Cultura General")
        print("4) Gestionar Arte y Musica")
        print("0) Salir")
        
        opc = input("Elige una opcion: ").strip()

        if opc == "1":
            crud_ingles()
        elif opc == "2":
            crud_python()
        elif opc == "3":
            crud_cultura()
        elif opc == "4":
            crud_arte_musica()
        elif opc == "0":
            print("Cerrando panel admin...")
            seguir = False
        else:
            print("Opcion invalida.")

