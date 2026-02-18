"""Crea un diccionario que admita varios niveles de dificultad.
Primero, haz que el usuario seleccione el nivel, luego selecciona aleatoriamente una palabra de la lista asociada con esta dificultad.
Grabar voz → transcribir → traducir → comparar.
Una vez que el jugador cometa 3 errores, el juego debe terminar."""
import speech_recognition as sr
import random   
import time
import googletrans
from googletrans import Translator
# Diccionario de palabras en español y sus traducciones en inglés
palabras = {    
    "fácil": {
        "gato": "cat",
        "perro": "dog",
        "casa": "house",
        "árbol": "tree",
        "libro": "book"
    },
    "medio": {
        "coche": "car",
        "sol": "sun",
        "luna": "moon",
        "agua": "water",
        "fuego": "fire"
    },
    "difícil": {
        "mariposa": "butterfly",
        "elefante": "elephant",
        "jirafa": "giraffe",
        "delfín": "dolphin",
        "cangrejo": "crab"
    }
}
# Función para obtener una palabra aleatoria del diccionario según el nivel de dificultad
def obtener_palabra(nivel):
    palabra_espanol = random.choice(list(palabras[nivel].keys()))
    traduccion_ingles = palabras[nivel][palabra_espanol]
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
    print("Selecciona el nivel de dificultad: fácil, medio, difícil")
    nivel = input().lower()
    if nivel not in palabras:
        print("Nivel no válido. Selecciona entre fácil, medio o difícil.")
        return
    errores = 0
    while errores < 3:
        palabra_espanol, traduccion_ingles = obtener_palabra(nivel)
        print(f"Traduce la palabra: {palabra_espanol}")
        respuesta = reconocer_habla()
        if respuesta:
            if respuesta == traduccion_ingles:
                print("¡Correcto!")
            else:
                print(f"Incorrecto. La traducción correcta es: {traduccion_ingles}")
                errores += 1
                print(f"Errores: {errores}/3")
        time.sleep(1)
    print("¡Juego terminado! Has cometido 3 errores.")
if __name__ == "__main__":
    jugar()



