from auth import iniciar_sesion, registrar_usuario
from menu import menu_jugador, menu_admin

# aca empieza el programa
def main():
    print("Bienvenido a Crudzaso Games")
    # al principio intente usar un for pero mejor use while jaja
    seguir = True
    while seguir:
        print("\n--- MENU INICIAL ---")
        print("1) Iniciar sesion")
        print("2) Registrar usuario")
        print("0) Salir")
        opc = input("Elige una opcion: ").strip()

        if opc == "1":
            user = iniciar_sesion()
            if user:
                # checar si es admin
                if user == "admin":
                    menu_admin()
                else:
                    menu_jugador(user)
        elif opc == "2":
            registrar_usuario()
        elif opc == "0":
            print("Saliendo del programa...")
            seguir = False
        else:
            print("Opcion invalida.")

if __name__ == "__main__":
    main()
