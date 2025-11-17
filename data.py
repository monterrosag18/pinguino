import random

# aca estan todas las preguntas de arte y musica
# las separe en 3 niveles de dificultad

# preguntas faciles (5)
arte_musica_faciles = [
    {"texto": "¿Quién pintó la Mona Lisa?", "opciones": ["Leonardo da Vinci", "Picasso", "Van Gogh", "Monet"], "correcta": 0},
    {"texto": "¿Cuál de estos es un instrumento de cuerda?", "opciones": ["Flauta", "Violín", "Trompeta", "Xilófono"], "correcta": 1},
    {"texto": "¿Qué nota musical viene después de 'Do'?", "opciones": ["Mi", "Re", "Fa", "Si"], "correcta": 1},
    {"texto": "¿Quién pintó 'La noche estrellada'?", "opciones": ["Van Gogh", "Dalí", "Picasso", "Rembrandt"], "correcta": 0},
    {"texto": "¿Cuál de estos es un género musical?", "opciones": ["Cubismo", "Surrealismo", "Jazz", "Impresionismo"], "correcta": 2}
]

# nivel intermedio (5)
arte_musica_intermedias = [
    {"texto": "¿Quién compuso 'Für Elise'?", "opciones": ["Mozart", "Bach", "Beethoven", "Chopin"], "correcta": 2},
    {"texto": "El estilo 'Impresionismo' es asociado con:", "opciones": ["Dalí", "Monet", "Frida Kahlo", "Warhol"], "correcta": 1},
    {"texto": "¿Cuál es el tempo de 'Allegro'?", "opciones": ["Lento", "Rápido", "Muy lento", "Moderado"], "correcta": 1},
    {"texto": "¿Quién pintó 'Las Meninas'?", "opciones": ["Velázquez", "Goya", "El Greco", "Murillo"], "correcta": 0},
    {"texto": "¿Qué instrumento se usa en flamenco?", "opciones": ["Guitarra española", "Violín", "Piano", "Saxofón"], "correcta": 0}
]

# nivel dificil (5) - estas me costaron mas jaja
arte_musica_dificiles = [
    {"texto": "En música, ¿qué indica 'ff'?", "opciones": ["Muy suave", "Muy fuerte", "Moderado", "Creciente"], "correcta": 1},
    {"texto": "¿Qué pintor es clave en el Cubismo?", "opciones": ["Picasso", "Matisse", "Kandinsky", "Seurat"], "correcta": 0},
    {"texto": "¿Qué es un 'ostinato'?", "opciones": ["Escala descendente", "Acorde disonante", "Patrón repetido", "Silencio prolongado"], "correcta": 2},
    {"texto": "¿Quién compuso 'La Traviata'?", "opciones": ["Verdi", "Puccini", "Mozart", "Rossini"], "correcta": 0},
    {"texto": "¿Qué técnica pictórica usa huevo?", "opciones": ["Óleo", "Acuarela", "Temple", "Fresco"], "correcta": 2}
]

# un diccionario para agrupar todas las categorias
CATEGORIA_ARTE_MUSICA = {
    "faciles": arte_musica_faciles,
    "intermedias": arte_musica_intermedias,
    "dificiles": arte_musica_dificiles
}

# preguntas de ingles
# nivel facil
ingles_faciles = [
    {"texto": "¿Cuál es la traducción de 'Hello'?", "opciones": ["Hola", "Adiós", "Gracias", "Por favor"], "correcta": 0},
    {"texto": "¿Qué significa 'Good morning'?", "opciones": ["Buenas noches", "Buenos días", "Buenas tardes", "Hasta luego"], "correcta": 1},
    {"texto": "¿Cómo se dice 'agua' en inglés?", "opciones": ["Water", "Wind", "Wave", "Wall"], "correcta": 0},
    {"texto": "¿Cuál es el opuesto de 'hot'?", "opciones": ["Big", "Cold", "Fast", "Small"], "correcta": 1},
    {"texto": "¿Qué significa 'Please'?", "opciones": ["Adiós", "Por favor", "Sí", "No"], "correcta": 1}
]

# Nivel intermedio - gramática y expresiones cotidianas
ingles_intermedias = [
    {"texto": "Completa: 'I _____ to the store yesterday'", "opciones": ["go", "went", "goes", "going"], "correcta": 1},
    {"texto": "¿Cuál es el presente perfecto de 'eat'?", "opciones": ["Eated", "Have eaten", "Has eat", "Eating"], "correcta": 1},
    {"texto": "¿Qué significa 'It's raining cats and dogs'?", "opciones": ["Llueve poco", "Llueve mucho", "Hay gatos y perros", "Hace sol"], "correcta": 1},
    {"texto": "Completa: 'If I _____ you, I would help'", "opciones": ["was", "were", "am", "been"], "correcta": 1},
    {"texto": "¿Cuál es la pregunta correcta? 'Where _____ you born?'", "opciones": ["are", "were", "was", "be"], "correcta": 1}
]

# Nivel difícil - expresiones idiomáticas y gramática avanzada
ingles_dificiles = [
    {"texto": "¿Qué significa 'break the ice'?", "opciones": ["Romper hielo literalmente", "Iniciar una conversación", "Tomar un descanso", "Llorar"], "correcta": 1},
    {"texto": "Completa: 'Had I known, I _____ come earlier'", "opciones": ["would have", "had", "will have", "would"], "correcta": 0},
    {"texto": "¿Cuál es la forma correcta? 'Neither the teacher nor the students _____ ready'", "opciones": ["was", "are", "were", "is"], "correcta": 1},
    {"texto": "¿Qué significa 'serendipity'?", "opciones": ["Tristeza", "Hallazgo afortunado", "Envidia", "Soledad"], "correcta": 1},
    {"texto": "Completa: 'I wish I _____ more time to study'", "opciones": ["have", "had", "would have", "having"], "correcta": 1}
]

# Agrupar preguntas de inglés
CATEGORIA_INGLES = {
    "faciles": ingles_faciles,
    "intermedias": ingles_intermedias,
    "dificiles": ingles_dificiles
}

# Preguntas de Python
# Nivel fácil - conceptos básicos
python_faciles = [
    {"texto": "¿Cuál es el tipo de dato para guardar texto?", "opciones": ["int", "str", "float", "bool"], "correcta": 1},
    {"texto": "¿Qué función imprime en pantalla?", "opciones": ["input()", "print()", "len()", "type()"], "correcta": 1},
    {"texto": "¿Cómo se crea un comentario en Python?", "opciones": ["// comentario", "# comentario", "<!-- comentario -->", "// comentario //"], "correcta": 1},
    {"texto": "¿Qué estructura se usa para repetir código?", "opciones": ["if", "while", "def", "class"], "correcta": 1},
    {"texto": "¿Cuál es el índice del primer elemento de una lista?", "opciones": ["1", "0", "-1", "None"], "correcta": 1}
]

# Nivel intermedio - funciones y estructuras
python_intermedias = [
    {"texto": "¿Qué devuelve 'len([1, 2, 3])'?", "opciones": ["1", "2", "3", "0"], "correcta": 2},
    {"texto": "¿Cuál es la diferencia entre list y tuple?", "opciones": ["Las tuples son mutables", "Las listas son inmutables", "Las tuples son inmutables", "No hay diferencia"], "correcta": 2},
    {"texto": "¿Qué hace 'range(5)'?", "opciones": ["Crea un rango de 5 a infinito", "Crea números del 0 al 4", "Crea números del 1 al 5", "Genera un error"], "correcta": 1},
    {"texto": "¿Cuál es la forma correcta de definir una función?", "opciones": ["function mi_funcion():", "def mi_funcion():", "func mi_funcion():", "define mi_funcion():"], "correcta": 1},
    {"texto": "¿Qué tipo de dato es {'nombre': 'Juan', 'edad': 30}?", "opciones": ["list", "tuple", "dict", "set"], "correcta": 2}
]

# Nivel difícil - programación avanzada
python_dificiles = [
    {"texto": "¿Cuál es el resultado de 'isinstance(5, int)'?", "opciones": ["5", "True", "False", "Error"], "correcta": 1},
    {"texto": "¿Qué es una comprensión de lista (list comprehension)?", "opciones": ["Un comentario", "Una forma compacta de crear listas", "Una función", "Un tipo de dato"], "correcta": 1},
    {"texto": "¿Qué hace '@property' en Python?", "opciones": ["Crea una variable", "Define una propiedad calculada", "Importa un módulo", "Crea un comentario"], "correcta": 1},
    {"texto": "¿Qué es un 'lambda' en Python?", "opciones": ["Una variable", "Una función anónima", "Un bucle", "Un condicional"], "correcta": 1},
    {"texto": "¿Cuál es la diferencia entre 'shallow copy' y 'deep copy'?", "opciones": ["No hay diferencia", "Copian objetos anidados diferente", "Uno es más rápido", "No se pueden usar en listas"], "correcta": 1}
]

# Agrupar preguntas de Python
CATEGORIA_PYTHON = {
    "faciles": python_faciles,
    "intermedias": python_intermedias,
    "dificiles": python_dificiles
}

# Preguntas de Cultura General
# Nivel fácil - datos básicos y famosos
cultura_faciles = [
    {"texto": "¿Cuál es la capital de Francia?", "opciones": ["Lyon", "París", "Marsella", "Toulouse"], "correcta": 1},
    {"texto": "¿En qué continente está Japón?", "opciones": ["Europa", "América", "Asia", "África"], "correcta": 2},
    {"texto": "¿Cuántos lados tiene un triángulo?", "opciones": ["2", "3", "4", "5"], "correcta": 1},
    {"texto": "¿Quién escribió 'Don Quijote'?", "opciones": ["Gabriel García Márquez", "Miguel de Cervantes", "Jorge Luis Borges", "Julio Cortázar"], "correcta": 1},
    {"texto": "¿Cuál es el planeta más grande del sistema solar?", "opciones": ["Saturno", "Júpiter", "Neptuno", "Tierra"], "correcta": 1}
]

# Nivel intermedio - historia y geografía
cultura_intermedias = [
    {"texto": "¿En qué año comenzó la Segunda Guerra Mundial?", "opciones": ["1937", "1939", "1941", "1945"], "correcta": 1},
    {"texto": "¿Quién fue el primer presidente de los EE.UU.?", "opciones": ["Thomas Jefferson", "George Washington", "Benjamin Franklin", "John Adams"], "correcta": 1},
    {"texto": "¿Cuál es el río más largo del mundo?", "opciones": ["Amazonas", "Nilo", "Yangtsé", "Misisipi"], "correcta": 1},
    {"texto": "¿En qué período artístico vivió Leonardo da Vinci?", "opciones": ["Gótico", "Renacimiento", "Barroco", "Romanticismo"], "correcta": 1},
    {"texto": "¿Cuál es la lengua más hablada del mundo?", "opciones": ["Español", "Inglés", "Chino mandarín", "Árabe"], "correcta": 2}
]

# Nivel difícil - eventos históricos y conceptos
cultura_dificiles = [
    {"texto": "¿Cuál fue el tratado que terminó la Primera Guerra Mundial?", "opciones": ["Tratado de Versalles", "Tratado de Westfalia", "Tratado de París", "Paz de Westfalia"], "correcta": 0},
    {"texto": "¿Quién fue el filósofo que dijo 'Cogito, ergo sum'?", "opciones": ["Platón", "Aristóteles", "René Descartes", "Immanuel Kant"], "correcta": 2},
    {"texto": "¿En qué año cayó el Muro de Berlín?", "opciones": ["1987", "1989", "1991", "1993"], "correcta": 1},
    {"texto": "¿Cuál es la capital más antigua del mundo?", "opciones": ["Roma", "Atenas", "Damasco", "Jerusalén"], "correcta": 2},
    {"texto": "¿Cuántas repúblicas soviéticas formaban la URSS?", "opciones": ["10", "13", "15", "18"], "correcta": 2}
]

# Agrupar preguntas de Cultura
CATEGORIA_CULTURA = {
    "faciles": cultura_faciles,
    "intermedias": cultura_intermedias,
    "dificiles": cultura_dificiles
}

# Diccionario maestro con todas las categorías
TODAS_LAS_CATEGORIAS = {
    "arte_musica": CATEGORIA_ARTE_MUSICA,
    "ingles": CATEGORIA_INGLES,
    "python": CATEGORIA_PYTHON,
    "cultura": CATEGORIA_CULTURA
}

# Esta función saca preguntas aleatorias de la dificultad que le pases
def obtener_preguntas_aleatorias(dificultad, cantidad=3, categoria="arte_musica"):
    # Obtener la categoría y luego el nivel de dificultad
    if categoria not in TODAS_LAS_CATEGORIAS:
        print(f"Categoría '{categoria}' no encontrada.")
        return []
    
    preguntas = TODAS_LAS_CATEGORIAS[categoria][dificultad]
    # usar random.sample para que no se repitan
    return random.sample(preguntas, min(cantidad, len(preguntas)))

