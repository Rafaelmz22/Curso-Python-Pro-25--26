import pyttsx3
import speech_recognition as sr
import subprocess
import time

def hablar(texto):
    print(f"Asistente: {texto}")
    comando = (
        'Add-Type -AssemblyName System.Speech;'
        '$voz = New-Object System.Speech.Synthesis.SpeechSynthesizer;'
        '$voz.SelectVoice("Microsoft Sabina Desktop");'
        '$voz.Rate = 0;'
        '$voz.Volume = 100;'
        f'$voz.Speak("{texto}")'
    )
    subprocess.run(['powershell', '-Command', comando], shell=True)
    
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
    subprocess.Popen(comando_shell, shell=True)

def ejecutar_comando(comando):
    if not comando:
        return True

    if "abre spotify" in comando:
        hablar("Abriendo Spotify")
        abrir("start spotify")
    elif "abre navegador" in comando or "abre edge" in comando:
        hablar("Abriendo Microsoft Edge")
        abrir("start msedge")
    elif "abre bloc de notas" in comando:
        hablar("Abriendo el bloc de notas")
        abrir("start notepad")
    elif "salir" in comando:
        hablar("Hasta la proxima")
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