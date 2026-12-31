"""
PROYECTO INTEGRADOR - LÓGICA DE PROGRAMACIÓN
Programa:    Generador Seguro de Contraseñas
Estudiante:  Danny Cordova
Carrera:     Ingeniería en Inteligencia Artificial (UIDE)
Docente:     Ing. Mónica Patricia Salazar Tapia

El programa crea contraseñas y frases difíciles de adivinar, revisa qué tan
fuerte es una contraseña y enseña buenas prácticas de seguridad.
Todo queda en la memoria: ninguna contraseña se guarda en un archivo.

El código está ordenado en las 3 capas del diagrama de arquitectura:
    1. Capa de datos
    2. Capa de lógica
    3. Capa de presentación (menú)
"""

import math      # logaritmo para calcular la entropía
import secrets   # azar seguro (random no sirve para contraseñas)
import string    # letras y números ya listos


# =====================================================================
# 1. CAPA DE DATOS
# =====================================================================

# Tupla de tuplas: no se puede modificar mientras el programa funciona.
# Cada elemento tiene (nombre del tipo, caracteres de ese tipo).
CONJUNTOS = (
    ("mayusculas", string.ascii_uppercase),   # A-Z  (26)
    ("minusculas", string.ascii_lowercase),   # a-z  (26)
    ("numeros", string.digits),               # 0-9  (10)
    ("simbolos", "!@#$%&*-_=+?."),            # símbolos que casi todas las páginas aceptan (13)
)

# Límites del programa
LONGITUD_MINIMA = 8
LONGITUD_MAXIMA = 64
CANTIDAD_MAXIMA = 10
PALABRAS_MINIMAS = 5
PALABRAS_MAXIMAS = 10

# Límites de entropía (en bits) para clasificar la fortaleza
BITS_MEDIA = 45
BITS_FUERTE = 70

# Diccionario: configuración actual (el usuario la cambia con la opción 1)
configuracion = {
    "longitud": 16,
    "mayusculas": True,
    "minusculas": True,
    "numeros": True,
    "simbolos": True,
}

# Lista: contraseñas creadas en esta sesión (cada elemento es un diccionario)
historial = []

# Tupla: partes muy usadas en contraseñas, fáciles de adivinar
PARTES_COMUNES = (
    "contraseña", "contrasena", "password", "qwerty", "asdfgh", "123456",
    "abc123", "admin", "hola", "teamo", "iloveyou", "bienvenido",
    "ecuador", "quito", "guayaquil", "barcelona", "usuario", "clave",
)

# Marca que reemplaza a una parte predecible al evaluar (no se puede teclear)
MARCA = "\0"

# Tupla: consejos de la opción 7
CONSEJOS = (
    "Usa una contraseña distinta para cada cuenta.",
    "Prefiere contraseñas largas: 12 caracteres o más.",
    "No uses tu nombre, tu cédula ni tu fecha de nacimiento.",
    "Activa la verificación en dos pasos, sobre todo en correo y banca.",
    "Guarda tus contraseñas en un gestor, no en notas ni en capturas.",
    "Nunca compartas tu contraseña ni tus códigos por mensaje o llamada.",
    "Cambia la contraseña si te avisan de una filtración.",
)

# Lista: banco de 256 palabras sin tildes, para las frases de contraseña.
# split() separa el texto en los espacios y devuelve una lista.
PALABRAS = """
abeja abrigo aceite acero agua aguja aldea alfombra algodon almeja almendra amigo ancla anillo antena arado
arbol arcilla arena armario arpa arroz asiento atleta autobus avena avion azucar bahia baile balcon ballena
balon bambu banco bandera barco barro baston batido baul bebida bicicleta bigote bodega bolsa bombero bosque
botella bravo brisa bronce brujula bufanda buho burbuja caballo cabra cacao cactus cadena cafe caja calabaza
camello camino campana canasta cancion canela canoa cantaro capitan caracol carbon carpa carta casa cascada castillo
cebolla cedro ceibo cereza cesta chaleco chocolate cielo cigarra cine ciruela ciudad clavel cobre cocina codo
cohete colina collar colmena cometa conejo copa coral corona correo cortina costa crema cristal cuaderno cuchara
cuento cuerda cueva delfin desierto diamante dibujo dragon durazno eclipse elefante escalera escudo esfera espada
espejo espiga esponja estrella estufa fabrica falda faro fiesta flauta flecha flor foca fogata fresa fuente
galleta gallo ganso garza gato gaviota gigante girasol globo golondrina gorra granja grillo guante guitarra hacha
halcon hamaca harina helado hierro higo hoja hormiga horno huerto iguana iman invierno isla jabon jaguar jardin
jarra jirafa jugo kiwi ladrillo lago lampara lana lapiz laurel leche lechuza leon libro limon linterna llama
llave lluvia lobo loro luna madera maiz maleta mango manta manzana mapa mariposa martillo mesa miel molino
monte moneda mono muelle naranja nido nieve nube nuez oceano oliva olla orilla oso oveja pala palmera
paloma pan papaya pared pelota pera piano piedra pino pirata planeta playa pluma pueblo puente quinoa rana
raton reloj remo rio robot roca rosa rueda sal selva semilla sendero
""".split()


# =====================================================================
# 2. CAPA DE LÓGICA
# =====================================================================

def validar_entrada(mensaje, minimo, maximo):
    """Pide un número entero hasta que esté entre minimo y maximo."""
    while True:
        texto = input(mensaje)
        try:
            numero = int(texto)
        except ValueError:
            # Entra aquí si escribe letras, decimales o nada
            print("  Error: escribe un número entero.")
            continue   # vuelve a preguntar

        if numero < minimo or numero > maximo:
            print(f"  Error: el número debe estar entre {minimo} y {maximo}.")
        else:
            return numero


def validar_si_no(mensaje):
    """Pregunta sí o no. Devuelve True si la respuesta es sí."""
    while True:
        respuesta = input(mensaje + " (s/n): ").strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        elif respuesta in ("n", "no"):
            return False
        else:
            print("  Error: responde con s o n.")


def configurar_opciones():
    """CU1: cambia la longitud y los tipos de caracteres."""
    longitud = validar_entrada(
        f"Longitud ({LONGITUD_MINIMA} a {LONGITUD_MAXIMA}): ",
        LONGITUD_MINIMA, LONGITUD_MAXIMA)

    # Se repite hasta que el usuario elija al menos un tipo
    while True:
        mayusculas = validar_si_no("¿Incluir mayúsculas?")
        minusculas = validar_si_no("¿Incluir minúsculas?")
        numeros = validar_si_no("¿Incluir números?")
        simbolos = validar_si_no("¿Incluir símbolos?")

        if not (mayusculas or minusculas or numeros or simbolos):
            print("  Error: elige al menos un tipo de carácter.")
        else:
            break

    # Los datos ya son correctos: se guardan en el diccionario
    configuracion["longitud"] = longitud
    configuracion["mayusculas"] = mayusculas
    configuracion["minusculas"] = minusculas
    configuracion["numeros"] = numeros
    configuracion["simbolos"] = simbolos
    print("\nConfiguración guardada.")
    mostrar_configuracion()


def generar_contrasena(opciones):
    """CU2: crea una contraseña con las opciones recibidas."""
    permitidos = ""    # todos los caracteres que se pueden usar
    caracteres = []    # lista donde se arma la contraseña

    # Paso 1: un carácter obligatorio de cada tipo elegido
    for nombre, conjunto in CONJUNTOS:
        if opciones[nombre]:
            permitidos += conjunto
            caracteres.append(secrets.choice(conjunto))

    # Paso 2: completar al azar hasta llegar a la longitud pedida
    while len(caracteres) < opciones["longitud"]:
        caracteres.append(secrets.choice(permitidos))

    # Paso 3: mezclar, para que los obligatorios no queden siempre al inicio
    secrets.SystemRandom().shuffle(caracteres)

    # Paso 4: unir la lista en un solo texto
    return "".join(caracteres)


def generar_frase(cantidad, separador):
    """CU4: une palabras al azar y un número. Devuelve la frase y sus bits."""
    partes = []
    for i in range(cantidad):
        palabra = secrets.choice(PALABRAS)
        partes.append(palabra.capitalize())

    numero = secrets.randbelow(90) + 10   # número del 10 al 99
    partes.append(str(numero))

    # Entropía real: depende de cuántas palabras hay en el banco,
    # no de cuántas letras tiene la frase
    bits = cantidad * math.log2(len(PALABRAS)) + math.log2(90)
    return separador.join(partes), bits


def clasificar(bits):
    """Convierte los bits de entropía en un nivel."""
    if bits < BITS_MEDIA:
        return "DÉBIL"
    elif bits < BITS_FUERTE:
        return "MEDIA"
    else:
        return "FUERTE"


def evaluar_fortaleza(clave):
    """
    CU5: calcula el nivel de fortaleza de una contraseña.
    Devuelve el nivel, los bits de entropía y una lista de recomendaciones.

    Entropía = longitud x log2(caracteres posibles)
    Las partes predecibles (palabras comunes, años, 1234, aaaa) casi no suman.
    """
    recomendaciones = []

    # 1. Revisar qué tipos de caracteres tiene
    tiene = {"mayusculas": False, "minusculas": False,
             "numeros": False, "simbolos": False}
    for caracter in clave:
        if caracter.isupper():
            tiene["mayusculas"] = True
        elif caracter.islower():
            tiene["minusculas"] = True
        elif caracter.isdigit():
            tiene["numeros"] = True
        else:
            tiene["simbolos"] = True

    # 2. Sumar los caracteres posibles y contar los tipos usados
    posibles = 0
    tipos = 0
    for nombre, conjunto in CONJUNTOS:
        if tiene[nombre]:
            posibles += len(conjunto)
            tipos += 1

    # 3. Reducir las partes comunes: cada una vale como un solo carácter
    resto = clave.lower()
    for parte in PARTES_COMUNES:
        if parte in resto:
            resto = resto.replace(parte, MARCA)
            recomendaciones.append(f"Evita usar «{parte}»: es muy común.")

    # 4. Reducir los años (1900 a 2099)
    for inicio in range(len(resto) - 3):
        grupo = resto[inicio:inicio + 4]
        if grupo.isdigit() and grupo[:2] in ("19", "20"):
            resto = resto.replace(grupo, MARCA)
            recomendaciones.append("Evita los años: son fáciles de adivinar.")
            break

    # 5. No contar secuencias ni repeticiones de 3 o más (abc, 321, aaa)
    efectiva = len(resto)
    hay_secuencia = False
    for i in range(2, len(resto)):
        salto1 = ord(resto[i - 1]) - ord(resto[i - 2])
        salto2 = ord(resto[i]) - ord(resto[i - 1])
        if salto1 == salto2 and salto1 in (-1, 0, 1) and resto[i] != MARCA:
            efectiva -= 1
            hay_secuencia = True
    if hay_secuencia:
        recomendaciones.append("Evita secuencias o repeticiones como 1234 o aaaa.")

    # 6. Calcular la entropía y el nivel
    if posibles > 0:
        bits = efectiva * math.log2(posibles)
    else:
        bits = 0
    nivel = clasificar(bits)

    # Para ser FUERTE también necesita buena longitud y variedad
    if nivel == "FUERTE" and (len(clave) < 12 or (tipos < 3 and len(clave) < 16)):
        nivel = "MEDIA"

    # 7. Recomendaciones de longitud y variedad
    if len(clave) < 12:
        recomendaciones.append("Usa 12 caracteres o más.")
    if tipos < 3:
        recomendaciones.append("Combina mayúsculas, minúsculas, números y símbolos.")

    return nivel, bits, recomendaciones


def guardar_en_historial(tipo, clave, nivel):
    """Agrega una contraseña a la lista del historial (solo en memoria)."""
    historial.append({"tipo": tipo, "clave": clave, "nivel": nivel})


# =====================================================================
# 3. CAPA DE PRESENTACIÓN
# =====================================================================

def mostrar_titulo(texto):
    """Imprime un título entre dos líneas."""
    print("\n" + "=" * 56)
    print(texto.center(56))
    print("=" * 56)


def mostrar_configuracion():
    """Muestra la longitud y los tipos de caracteres activos."""
    activos = []
    for nombre, conjunto in CONJUNTOS:
        if configuracion[nombre]:
            activos.append(nombre)
    print(f"Longitud: {configuracion['longitud']} | Tipos: {', '.join(activos)}")


def mostrar_nivel(nivel, bits):
    """Muestra el nivel con una barra de 20 espacios (llena = 100 bits)."""
    llenos = min(20, int(bits / 5))
    barra = "#" * llenos + "-" * (20 - llenos)
    print(f"Fortaleza:  [{barra}] {nivel} ({bits:.0f} bits)")


def opcion_generar_una():
    """CU2: genera y muestra una contraseña."""
    mostrar_configuracion()
    clave = generar_contrasena(configuracion)
    nivel, bits, recomendaciones = evaluar_fortaleza(clave)
    print(f"\nContraseña: {clave}")
    mostrar_nivel(nivel, bits)
    if nivel != "FUERTE":
        print("Sugerencia: aumenta la longitud o los tipos en la opción 1.")
    guardar_en_historial("Contraseña", clave, nivel)


def opcion_generar_varias():
    """CU3: genera de 1 a 10 contraseñas para que el usuario elija."""
    mostrar_configuracion()
    cantidad = validar_entrada(
        f"¿Cuántas contraseñas quieres? (1 a {CANTIDAD_MAXIMA}): ",
        1, CANTIDAD_MAXIMA)
    print()
    for numero in range(1, cantidad + 1):
        clave = generar_contrasena(configuracion)
        nivel, bits, recomendaciones = evaluar_fortaleza(clave)
        print(f"{numero:2}. {clave}   [{nivel}]")
        guardar_en_historial("Contraseña", clave, nivel)


def opcion_generar_frase():
    """CU4: genera y muestra una frase de contraseña."""
    cantidad = validar_entrada(
        f"¿Cuántas palabras? ({PALABRAS_MINIMAS} a {PALABRAS_MAXIMAS}): ",
        PALABRAS_MINIMAS, PALABRAS_MAXIMAS)
    separadores = ("-", ".", "_")
    print("Separador: 1) guion -   2) punto .   3) guion bajo _")
    eleccion = validar_entrada("Elige el separador (1 a 3): ", 1, 3)

    # La tupla empieza en la posición 0, por eso se resta 1
    frase, bits = generar_frase(cantidad, separadores[eleccion - 1])
    nivel = clasificar(bits)
    print(f"\nFrase:      {frase}")
    mostrar_nivel(nivel, bits)
    if nivel != "FUERTE":
        print("Sugerencia: con 8 palabras o más la frase llega a FUERTE.")
    guardar_en_historial("Frase", frase, nivel)


def opcion_evaluar():
    """CU5: evalúa una contraseña escrita por el usuario."""
    print("Por seguridad, prueba con un ejemplo y no con tu clave real.")
    clave = input("Contraseña a evaluar: ")
    if clave.strip() == "":
        print("  Error: no escribiste ninguna contraseña.")
        return

    nivel, bits, recomendaciones = evaluar_fortaleza(clave)
    print()
    mostrar_nivel(nivel, bits)
    if len(recomendaciones) == 0:
        print("Buen trabajo: no hay recomendaciones.")
    else:
        print("Recomendaciones:")
        for recomendacion in recomendaciones:
            print(f"  - {recomendacion}")
    print("(Esta contraseña no se guarda en el historial.)")


def mostrar_historial():
    """CU6: muestra las contraseñas creadas en esta sesión."""
    if len(historial) == 0:
        print("Todavía no has generado contraseñas.")
        return

    posicion = 1
    for registro in historial:
        print(f"{posicion:2}. {registro['tipo']:<10} [{registro['nivel']}]  {registro['clave']}")
        posicion += 1
    print(f"\nTotal: {len(historial)}. Se borran al salir del programa.")


def mostrar_consejos():
    """CU7: muestra las buenas prácticas de seguridad."""
    for numero in range(len(CONSEJOS)):
        print(f"{numero + 1}. {CONSEJOS[numero]}")


def mostrar_menu():
    """Muestra las 8 opciones del programa."""
    mostrar_titulo("GENERADOR SEGURO DE CONTRASEÑAS")
    print("1. Configurar opciones")
    print("2. Generar una contraseña segura")
    print("3. Generar varias contraseñas")
    print("4. Generar una frase de contraseña")
    print("5. Evaluar la fortaleza de una contraseña")
    print("6. Ver el historial de la sesión")
    print("7. Ver consejos de seguridad")
    print("8. Salir")


def main():
    """Función principal: repite el menú hasta que el usuario elige Salir."""
    while True:
        mostrar_menu()
        opcion = validar_entrada("\nElige una opción (1 a 8): ", 1, 8)

        if opcion == 1:
            mostrar_titulo("CONFIGURAR OPCIONES")
            configurar_opciones()
        elif opcion == 2:
            mostrar_titulo("CONTRASEÑA SEGURA")
            opcion_generar_una()
        elif opcion == 3:
            mostrar_titulo("VARIAS CONTRASEÑAS")
            opcion_generar_varias()
        elif opcion == 4:
            mostrar_titulo("FRASE DE CONTRASEÑA")
            opcion_generar_frase()
        elif opcion == 5:
            mostrar_titulo("EVALUAR FORTALEZA")
            opcion_evaluar()
        elif opcion == 6:
            mostrar_titulo("HISTORIAL DE LA SESIÓN")
            mostrar_historial()
        elif opcion == 7:
            mostrar_titulo("CONSEJOS DE SEGURIDAD")
            mostrar_consejos()
        else:
            # CU8: borra el historial y termina el bucle
            historial.clear()
            print("\nHistorial borrado. ¡Gracias por usar el programa!")
            break

        input("\nPresiona Enter para volver al menú...")


# El programa empieza aquí
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Si se cierra con Ctrl + C, termina sin mostrar un error
        historial.clear()
        print("\n\nPrograma cerrado. Historial borrado.")
