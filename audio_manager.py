from vosk import Model, KaldiRecognizer
import sounddevice as sd
import json
import numpy as np

# Configuración
samplerate = 16000
model = Model("vosk-model-small-es-0.42")
recognizer = KaldiRecognizer(model, samplerate)

def escuchar():
    """Graba audio, lo convierte a formato compatible y devuelve el texto."""
    print("Escuchando...")
    # Grabamos 5 segundos en un array de numpy
    audio = sd.rec(int(5 * samplerate), samplerate=samplerate,
                   channels=1, dtype='int16')
    sd.wait()  # Esperar a que termine la grabación
    
    # CONVERSIÓN CRÍTICA: Convertimos el array a bytes puros
    audio_data = audio.tobytes()
    
    # Procesar el audio
    if recognizer.AcceptWaveform(audio_data):
        result = json.loads(recognizer.Result())
    else:
        result = json.loads(recognizer.FinalResult())
        
    texto = result.get("text", "")
    print(f"DEBUG: He escuchado: '{texto}'") # Esto aparecerá en tu terminal
    return texto