"""
Gestión de usuarios (registro e inicio de sesión).

Este módulo mantiene los usuarios en memoria durante la ejecución.
Se integra con el `player` de audio para reproducir un jingle de intro
mientras el usuario está en la pantalla de registro o login.
"""

from sound_player import player

# Almacenamiento de usuarios (en memoria durante la sesión)
users = {
    "admin": "admin"  # cuenta de administrador por defecto
}


def registrar_usuario():
    """
    Permite registrar un nuevo usuario.
    Durante el registro se reproduce el jingle de intro en bucle.
    """
    # Intentar reproducir la música de intro (no bloquear si falla)
    try:
        player.play('sonidos/intro.wav', loop=True)
    except Exception:
        pass

    nombre = input("Nombre de usuario: ").strip()
    if not nombre:
        print("❌ El usuario no puede estar vacío.")
        player.stop()
        return
    if nombre in users:
        print("❌ Ese usuario ya existe.")
        player.stop()
        return

    password = input("Contraseña: ").strip()
    if not password:
        print("❌ La contraseña no puede estar vacía.")
        player.stop()
        return

    # Agregar el usuario al diccionario
    users[nombre] = password

    # Inicializar certificados para este usuario
    from certificados import inicializar_certificados_usuario
    inicializar_certificados_usuario(nombre)

    print("✅ Usuario registrado con éxito.")
    # Detener la música de intro al terminar
    try:
        player.stop()
    except Exception:
        pass


def iniciar_sesion():
    """
    Permite iniciar sesión con un máximo de 3 intentos.
    Reproduce el jingle de intro mientras el usuario intenta iniciar.
    """
    # Iniciar jingle de intro (loop)
    try:
        player.play('sonidos/intro.wav', loop=True)
    except Exception:
        pass

    intentos = 3  # dar 3 intentos al usuario
    while intentos > 0:
        print("\n" + "="*50)
        print("🔐 INICIAR SESIÓN")
        print("="*50)
        nombre = input("Usuario: ").strip()
        password = input("Contraseña: ").strip()

        # Verificar si existe el usuario y si la clave es correcta
        if nombre in users and users[nombre] == password:
            print("✅ Inicio de sesión exitoso.")

            # Inicializar certificados para este usuario
            from certificados import inicializar_certificados_usuario
            inicializar_certificados_usuario(nombre)

            # Detener la música de intro antes de entrar al juego
            try:
                player.stop()
            except Exception:
                pass

            return nombre

        intentos -= 1
        if intentos > 0:
            print(f"❌ Credenciales inválidas. Intentos restantes: {intentos}")
        else:
            print("❌ Se agotaron los intentos. Intenta más tarde.")

    # si llega acá es que se quedó sin intentos
    try:
        player.stop()
    except Exception:
        pass
    return None

