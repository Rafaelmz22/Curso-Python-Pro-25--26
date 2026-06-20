import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

puntuacion = 0
facil = ["gato", "perro", "manzana", "leche", "sol"]
medio = ["banano", "escuela", "amigo", "ventana", "amarillo"]
dificil = ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]

duration = 5  # segundos de grabación
sample_rate = 44100

dificultad = input("Elije una dificultad: | facil | medio | dificil | :")

while True:

    if dificultad == "facil":
        print("\nEljiste la dificultad facil cada palabra que pronuncies correctamente te dara 1 punto")
        palabra = random.choice(facil)
        time.sleep(1)
        puntos_ronda = 1

    elif dificultad == "medio":
        print("\nEljiste la dificultad media cada palabra que pronuncies correctamente te dara 3 punto")
        palabra = random.choice(medio)
        time.sleep(1)
        puntos_ronda = 3

    elif dificultad == "dificil":
        print("\nEljiste la dificultad dificil cada palabra que pronuncies correctamente te dara 5 punto")
        palabra = random.choice(dificil)
        time.sleep(1)
        puntos_ronda = 5

    print("\nPronuncia en ingles la palabra que aparece en pantalla:")
    print("\n",palabra,"\n")
    time.sleep(2)
    print("Habla ahora...")
    recording = sd.rec(
    int(duration * sample_rate), # el número de muestras a grabar
    samplerate=sample_rate,      # tasa de muestreo
    channels=1,                  # 1 significa grabación mono
    dtype="int16")               # tipo de datos para las muestras grabadas
    sd.wait()  # esperando a que termine la grabación

    wav.write("output.wav", sample_rate, recording)
    print("Grabación completa, ahora reconociendo...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
        try:
            text = recognizer.recognize_google(audio, language="en")
            translator = Translator()
            palabra_ingles = translator.translate(palabra, src="es", dest="en").text.lower()  

            text = text.lower().strip()
            palabra_ingles = palabra_ingles.lower().strip()

            print("Dijiste:", text)
            print("Esperado:", palabra_ingles)

            if palabra_ingles in text:
                print("Muy Bien")
                puntuacion += puntos_ronda
                print("Tu puntuacion es:", puntuacion)
                
            else:
                print("Incorrecto")

            juego = input("Quieres jugar de nuevo?")

            if juego == "si":
                cambio = input("Quieres cambiar la dificultad?")

                if cambio == "si":
                    dificultad = input("Nueva dificultad: | facil | medio | dificil | :")
                
            else:
                print("Tu puntuacion final es:",puntuacion)
                break
                

        except sr.UnknownValueError:             # - si Google no pudo entender el habla debido a ruido o silencio
            print("No se pudo reconocer el habla.")
            break
        except sr.RequestError as e:             # - si no hay conexión a Internet o la API no está disponible
            print(f"Error del servicio: {e}")
            break
