"""
Sistema de certificaciones para Crudzaso Games.

Cuando un jugador completa correctamente las preguntas de una categoría,
obtiene un certificado que acredita su exp en ese área.
El pingüino es el encargado de otorgar estas certificaciones.
"""

# Almacenamiento de certificados ganados (en memoria durante la sesión)
# Estructura: {"usuario": ["certificado1", "certificado2", ...]}
certificados_ganados = {}


def inicializar_certificados_usuario(usuario):
    """
    Crear el registro de certificados para un nuevo usuario.
    """
    if usuario not in certificados_ganados:
        certificados_ganados[usuario] = []


def otorgar_certificado(usuario, categoria, dificultad, puntaje_obtenido):
    """
    Otorga un certificado al usuario si aprobó correctamente.
    
    Parámetros:
    - usuario: nombre del usuario
    - categoria: tipo de conocimiento (arte_musica, ingles, python, cultura)
    - dificultad: nivel de las preguntas (faciles, intermedias, dificiles)
    - puntaje_obtenido: puntos logrados
    """
    
    # Títulos descriptivos según la categoría
    titulos_categoria = {
        "arte_musica": "Maestro en Arte y Música",
        "ingles": "Experto en Inglés",
        "python": "Desarrollador Python",
        "cultura": "Erudito en Cultura General"
    }
    
    # Descripción según el nivel
    descripcion_nivel = {
        "faciles": "Nivel Básico",
        "intermedias": "Nivel Intermedio",
        "dificiles": "Nivel Avanzado"
    }
    
    # Obtener el título y descripción
    titulo = titulos_categoria.get(categoria, "Certificado")
    nivel = descripcion_nivel.get(dificultad, "Desconocido")
    
    # Crear el certificado
    certificado = {
        "titulo": titulo,
        "categoria": categoria,
        "nivel": nivel,
        "puntaje": puntaje_obtenido,
        "puntos_totales": 3  # Siempre se hacen 3 preguntas
    }
    
    inicializar_certificados_usuario(usuario)
    
    # Verificar si ya tiene este certificado
    certificado_existente = buscar_certificado(usuario, categoria, dificultad)
    
    if certificado_existente is None:
        # Agregar el nuevo certificado
        certificados_ganados[usuario].append(certificado)
        return True
    else:
        # Si ya existe, verificar si mejoró el puntaje
        if puntaje_obtenido > certificado_existente["puntaje"]:
            # Actualizar con mejor puntaje
            certificados_ganados[usuario].remove(certificado_existente)
            certificados_ganados[usuario].append(certificado)
            return True
        else:
            return False


def buscar_certificado(usuario, categoria, dificultad):
    """
    Busca si el usuario ya tiene un certificado en esa categoría y nivel.
    """
    inicializar_certificados_usuario(usuario)
    
    for cert in certificados_ganados[usuario]:
        if cert["categoria"] == categoria and cert["nivel"] == dificultad:
            return cert
    
    return None


def mostrar_certificados(usuario):
    """
    Muestra todos los certificados ganados por el usuario.
    """
    inicializar_certificados_usuario(usuario)
    
    if len(certificados_ganados[usuario]) == 0:
        print("\n🐧 Aún no tienes certificados. ¡Juega para obtenerlos!")
        return
    
    print("\n" + "="*60)
    print("🏆 TUS CERTIFICACIONES - Otorgadas por el Pingüino 🐧")
    print("="*60)
    
    for idx, cert in enumerate(certificados_ganados[usuario], 1):
        print(f"\n📜 Certificado {idx}:")
        print(f"   Título: {cert['titulo']}")
        print(f"   Categoría: {cert['categoria'].replace('_', ' ').title()}")
        print(f"   Nivel: {cert['nivel']}")
        print(f"   Puntaje: {cert['puntaje']}/{cert['puntos_totales']}")
        print(f"   {'✓ COMPLETADO' if cert['puntaje'] == cert['puntos_totales'] else '⚠ PARCIAL'}")
    
    print("\n" + "="*60 + "\n")


def contar_certificados(usuario):
    """
    Retorna la cantidad total de certificados del usuario.
    """
    inicializar_certificados_usuario(usuario)
    return len(certificados_ganados[usuario])
