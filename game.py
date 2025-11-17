from data import obtener_preguntas_aleatorias
from certificados import otorgar_certificado, mostrar_certificados
from sound_player import player

# esta funcion es para jugar las preguntas
def jugar_preguntas(categoria="arte_musica", nombre_usuario=None):
    """
    Permite al usuario responder preguntas de una categoría.
    Reproduce un efecto de 'pregunta' al comenzar y un efecto de 'perdió'
    cuando el usuario no alcanza el puntaje mínimo.
    """
    # Asegurarnos de detener la música de intro (si venía sonando)
    try:
        player.stop()
    except Exception:
        pass

    # nombres de cada categoria
    nombres = {
        "arte_musica": "Arte y Musica",
        "ingles": "Ingles",
        "python": "Python",
        "cultura": "Cultura General"
    }

    nombre_cat = nombres.get(categoria, categoria)

    print(f"\nBienvenido a {nombre_cat}!")
    print("Demuestra cuanto sabes y obten tu certificacion")
    print("Elige dificultad: 1) faciles, 2) intermedias, 3) dificiles")
    dif = input("Opcion: ").strip()

    # mapear la opcion a la clave de dificultad
    if dif == "1":
        nivel = "faciles"
    elif dif == "2":
        nivel = "intermedias"
    elif dif == "3":
        nivel = "dificiles"
    else:
        print("Entrada invalida.")
        return

    # Reproducir efecto de pregunta (no bloqueante)
    try:
        player.play('sonidos/pregunta.wav', loop=False)
    except Exception:
        pass

    # obtener 3 preguntas random
    preguntas = obtener_preguntas_aleatorias(nivel, cantidad=3, categoria=categoria)

    if not preguntas:
        print("No hay preguntas disponibles en este nivel.")
        return

    pts = 0

    # recorrer cada pregunta
    for num, p in enumerate(preguntas, start=1):
        print(f"\nPregunta {num}: {p['texto']}")
        # mostrar las opciones
        for i, op in enumerate(p["opciones"]):
            print(f"{i}) {op}")

        resp = input("Tu respuesta (0-3): ").strip()

        # validar la respuesta del usuario
        if resp.isdigit():
            eleccion = int(resp)
        else:
            eleccion = -1 # si no es numero poner -1

        # comparar con la correcta
        if eleccion == p["correcta"]:
            print("Correcto.")
            pts += 1
        else:
            correcta = p["opciones"][p["correcta"]]
            print(f"Incorrecto. Correcta: {correcta}")

    # mostrar puntaje final
    print(f"\nTu puntaje: {pts}/{len(preguntas)}")

    # otorgar certificado si aprobo
    if nombre_usuario:
        if pts >= 2:  # aprueba si acierta 2 o mas
            print("FELICIDADES! Has obtenido tu certificacion")
            otorgar_certificado(nombre_usuario, categoria, nivel, pts)
            mostrar_certificados(nombre_usuario)
        else:
            # reproducir sonido de derrota si está disponible
            try:
                player.play('sonidos/perdio.wav', loop=False)
            except Exception:
                pass
            print("No esta vez, pero puedes intentarlo nuevamente")

    return pts
