from data import (
    arte_musica_faciles, arte_musica_intermedias, arte_musica_dificiles,
    ingles_faciles, ingles_intermedias, ingles_dificiles,
    python_faciles, python_intermedias, python_dificiles,
    cultura_faciles, cultura_intermedias, cultura_dificiles
)

# funcion auxiliar para elegir facil, intermedio o dificil
def seleccionar_lista(dic_listas):
    print("\nElige dificultad:")
    print("1) facil")
    print("2) intermedia")
    print("3) dificil")
    
    opc = input("Opcion: ").strip()
    
    if opc == "1":
        return dic_listas["faciles"]
    elif opc == "2":
        return dic_listas["intermedias"]
    elif opc == "3":
        return dic_listas["dificiles"]
    else:
        print("Entrada invalida.")
        return None


def listar_preguntas(lista):
    if len(lista) == 0:
        print("No hay preguntas en este nivel.")
        return
    
    # mostrar cada pregunta con su respuesta correcta
    for i, p in enumerate(lista):
        correcta = p['opciones'][p['correcta']]
        print(f"{i}) {p['texto']} (Correcta: {correcta})")


def crear_pregunta(lista):
    print("\n--- CREAR NUEVA PREGUNTA ---")
    
    # pedir el texto de la pregunta
    texto = input("Texto de la pregunta: ").strip()
    if not texto:
        print("La pregunta no puede estar vacia.")
        return
    
    # pedir las 4 opciones
    opciones = []
    for i in range(4):
        op = input(f"Opcion {i}: ").strip()
        if not op:
            print("Las opciones no pueden estar vacias.")
            return
        opciones.append(op)
    
    # pedir cual es la correcta (0, 1, 2 o 3)
    correcta_str = input("Cual es la opcion correcta? (0-3): ").strip()
    
    if not correcta_str.isdigit():
        print("Indice invalido.")
        return
    
    correcta = int(correcta_str)
    if correcta not in [0, 1, 2, 3]:
        print("Indice fuera de rango (0-3).")
        return
    
    # agregar la pregunta a la lista
    lista.append({
        "texto": texto,
        "opciones": opciones,
        "correcta": correcta
    })
    
    print("Pregunta creada exitosamente.")


def editar_pregunta(lista):
    if len(lista) == 0:
        print("No hay preguntas para editar.")
        return

    listar_preguntas(lista)
    
    idx_str = input("\nCual deseas editar? (indice): ").strip()
    
    if not idx_str.isdigit():
        print("Indice invalido.")
        return
    
    idx = int(idx_str)
    if idx < 0 or idx >= len(lista):
        print("Indice fuera de rango.")
        return

    # obtener la pregunta a editar
    pregunta = lista[idx]
    
    print("\n--- EDITAR PREGUNTA ---")
    
    # editar el texto
    print(f"Texto actual: {pregunta['texto']}")
    nuevo_texto = input("Nuevo texto (Enter para mantener): ").strip()
    if nuevo_texto:
        pregunta['texto'] = nuevo_texto

    # editar cada opcion
    for i in range(len(pregunta['opciones'])):
        op_actual = pregunta['opciones'][i]
        print(f"Opcion {i} actual: {op_actual}")
        nueva_op = input(f"Nueva opcion {i} (Enter para mantener): ").strip()
        if nueva_op:
            pregunta['opciones'][i] = nueva_op

    # editar la respuesta correcta
    nueva_correcta_str = input("Nuevo indice correcto (Enter para mantener): ").strip()
    if nueva_correcta_str:
        if nueva_correcta_str.isdigit():
            ind = int(nueva_correcta_str)
            if ind in [0, 1, 2, 3]:
                pregunta['correcta'] = ind
            else:
                print("Indice fuera de rango. Se mantiene el anterior.")
        else:
            print("Entrada invalida. Se mantiene el indice anterior.")

    print("Pregunta editada exitosamente.")


def eliminar_pregunta(lista):
    if len(lista) == 0:
        print("No hay preguntas para eliminar.")
        return

    # primero mostrar las preguntas
    listar_preguntas(lista)
    
    idx_str = input("\nCual deseas eliminar? (indice): ").strip()
    
    if not idx_str.isdigit():
        print("Indice invalido.")
        return
    
    idx = int(idx_str)
    if idx < 0 or idx >= len(lista):
        print("Indice fuera de rango.")
        return

    # pedir confirmacion por si acaso
    confirm = input("Estas seguro? (s/n): ").strip().lower()
    if confirm == "s":
        lista.pop(idx)
        print("Pregunta eliminada exitosamente.")
    else:
        print("Operacion cancelada.")


# menu principal del crud
def crud_generico(nombre_cat, dic_listas):
    seguir = True
    while seguir:
        print(f"\n--- CRUD - {nombre_cat} ---")
        print("1) Listar preguntas")
        print("2) Crear pregunta")
        print("3) Editar pregunta")
        print("4) Eliminar pregunta")
        print("0) Volver")
        
        opc = input("Elige una opcion: ").strip()

        if opc == "1":
            lista = seleccionar_lista(dic_listas)
            if lista is not None:
                listar_preguntas(lista)
        elif opc == "2":
            lista = seleccionar_lista(dic_listas)
            if lista is not None:
                crear_pregunta(lista)
        elif opc == "3":
            lista = seleccionar_lista(dic_listas)
            if lista is not None:
                editar_pregunta(lista)
        elif opc == "4":
            lista = seleccionar_lista(dic_listas)
            if lista is not None:
                eliminar_pregunta(lista)
        elif opc == "0":
            seguir = False
        else:
            print("Opcion invalida.")


# funciones para cada categoria
def crud_arte_musica():
    dic = {
        "faciles": arte_musica_faciles,
        "intermedias": arte_musica_intermedias,
        "dificiles": arte_musica_dificiles
    }
    crud_generico("Arte y Musica", dic)


def crud_ingles():
    dic = {
        "faciles": ingles_faciles,
        "intermedias": ingles_intermedias,
        "dificiles": ingles_dificiles
    }
    crud_generico("Ingles", dic)


def crud_python():
    dic = {
        "faciles": python_faciles,
        "intermedias": python_intermedias,
        "dificiles": python_dificiles
    }
    crud_generico("Python", dic)


def crud_cultura():
    dic = {
        "faciles": cultura_faciles,
        "intermedias": cultura_intermedias,
        "dificiles": cultura_dificiles
    }
    crud_generico("Cultura General", dic)
