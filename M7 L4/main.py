""" El jugador vea una palabra en español, El jugador debe pronunciar la traducción en ingles;
La aplicación grabe la voz, reconozca el habla y compare el resultado con la traducción."""

import speech_recognition as sr
import random
# Diccionario de palabras en español y sus traducciones en inglés
palabras = {
    "gato": "cat",
    "perro": "dog",
    "casa": "house",
    "árbol": "tree",
    "libro": "book",
    "coche": "car",
    "sol": "sun",
    "luna": "moon",
    "agua": "water",
    "fuego": "fire"
}
# Función para obtener una palabra aleatoria del diccionario
def obtener_palabra():
    palabra_espanol = random.choice(list(palabras.keys()))
    traduccion_ingles = palabras[palabra_espanol]
    return palabra_espanol, traduccion_ingles
# Función para grabar la voz del jugador y reconocer el habla
def reconocer_habla():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Pronuncia la traducción en inglés:")
        audio = r.listen(source)
    try:
        texto = r.recognize_google(audio, language="en-US")
        return texto.lower()
    except sr.UnknownValueError:
        print("No se pudo entender el audio.")
        return None
    except sr.RequestError as e:
        print(f"Error al solicitar resultados; {e}")
        return None
# Función principal del juego
def jugar():
    palabra_espanol, traduccion_ingles = obtener_palabra()
    print(f"Traduce la palabra: {palabra_espanol}")
    respuesta = reconocer_habla()
    if respuesta:
        if respuesta == traduccion_ingles:
            print("¡Correcto!")
        else:
            print(f"Incorrecto. La traducción correcta es: {traduccion_ingles}")

if __name__ == "__main__":    jugar()

"""Crea un diccionario que admita varios niveles de dificultad.
Primero, haz que el usuario seleccione el nivel, luego selecciona aleatoriamente una palabra de la lista asociada con esta dificultad.
Grabar voz → transcribir → traducir → comparar.
Lleva un registro de la puntuación y los errores.
Una vez que el jugador cometa 3 errores, el juego debe terminar.
¡Para asegurar una comparación precisa, convierte todo a minúsculas!"""



