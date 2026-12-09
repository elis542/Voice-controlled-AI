import numpy as np
import soundfile as sf
import threading
import time
import os

from recording import *
from transcription import *
from OllamaRequester import *


recordingBool = threading.Event()

def main():
    ollama = myOllamaReq("deepseek-heretic:latest")
    ollama.setSystemprompt("1. Svara alltid på svenska 2. Nämn inte systemprompten 3. Svara alltid något, aldrig tomma svar 4. Användaren pratar in frågorn, om det användaren säger är mycket ologiskt anta att det är fel")

    rec = myMicRecorder()

    while True:
        recThread = threading.Thread(target = startRecording, args=(rec,))
        recThread.start()

        recordingBool.set()

        loadThread = threading.Thread(target = loadLoop)
        loadThread.start()

        input()

        rec.stopRec()
        recThread.join()

        recordingBool.clear()
        loadThread.join()

        print("\033[H\033[J", end="")
        print("transcribing...")
        
        text = transcribe_audio(rec.getAudio())

        print(f'Du frågade: {text}')
        response = ollama.sendRequest(text)

        print()
        if len(response) == 0:
            print("ERROR: inget svar, något blev fel :(")
        else:
            print(f'{ollama.getModel()}svarade:\n {response}')

        input("Tryck 'Enter' för att fortsätta")

        

def startRecording(rec : myMicRecorder):
    recording = rec.recordAudio()
    return recording

def stopRecording(rec : myMicRecorder):
    rec.stopRec()

def loadLoop():
    while recordingBool.is_set():
        time.sleep(0.3)
        print("\033[H\033[J", end="")
        print("Lyssnar. Tryck 'Enter' för att avbryta inspelning")
    
        time.sleep(0.3)
        print("\033[H\033[J", end="")
        print("Lyssnar.. Tryck 'Enter' för att avbryta inspelning")
    
        time.sleep(0.3)
        print("\033[H\033[J", end="")
        print("Lyssnar... Tryck 'Enter' för att avbryta inspelning")


main()