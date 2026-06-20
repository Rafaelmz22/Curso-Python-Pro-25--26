import pyttsx3
import speech_recognition as sr
import os
import subprocess
import time

engine = pyttsx3.init()
voices = engine.getProperty('voices')

engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)
engine.setProperty('voice', voices[0].id)

def hablar(texto):
    print(f"Asistente: {texto}")
    e = pyttsx3.init()
    e.setProperty('rate', 150)
    e.setProperty('volume', 1.0)
    e.setProperty('voice', voices[0].id)
    e.say(texto)
    e.runAndWait()
    e.stop()

def escuchar():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Escuchando...")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            return ""
    try:
        return r.recognize_google(audio, language="es-ES").lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        print("Error de conexión con Google")
        return ""

def abrir(comando_shell):
    time.sleep(0.3)
    subprocess.Popen(comando_shell, shell=True)

def ejecutar_comando(comando):
    if not comando:
        return True

    if "abre spotify" in comando:
        abrir("start spotify")
        hablar("Abriendo Spotify")  # ← primero abre, luego habla
    elif "abre navegador" in comando or "abre edge" in comando:
        abrir("start msedge")
        hablar("Abriendo Microsoft Edge")  # ← mismo orden
    elif "abre bloc de notas" in comando:
        abrir("start notepad")
        hablar("Abriendo el bloc de notas")
    elif "salir" in comando:
        hablar("Adiós")
        return False

    return True


def main():
    hablar("Hola, soy tu asistente personal. ¿Qué deseas hacer?")
    activo = True
    while activo:
        texto = escuchar()
        activo = ejecutar_comando(texto)

if __name__ == "__main__":
    main()