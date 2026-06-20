import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator


duration = 5  # segundos de grabación
sample_rate = 44100

print("""
IDIOMA        CÓDIGO
----------------------
Inglés        en
Español       es
Ruso          ru
Portugués     pt
Indonesio     id
Polaco        pl
Italiano      it
Turco         tr
""")

idioma = input("Elige el codigo del idioma en el que desees tu traducción:\n")
print("Bienvenido al traductor")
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
        text = recognizer.recognize_google(audio, language="es")
        print("Dijiste:", text)

        translator = Translator()
        translated = translator.translate(text, dest=idioma)# el idioma es la variable de lo de arriba
        print("🌍 Traducción al inglés:", translated.text)

    except sr.UnknownValueError:             # - si Google no pudo entender el habla debido a ruido o silencio
        print("No se pudo reconocer el habla.")
    except sr.RequestError as e:             # - si no hay conexión a Internet o la API no está disponible
        print(f"Error del servicio: {e}")
