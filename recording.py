import sounddevice as sd
import numpy as np


class myMicRecorder:
    def __init__(self, seconds = 100, samplerate = 16000, blocking = True):
        self.seconds = seconds
        self.samplerate = samplerate
        self.block = blocking

        self.recording = sd
        self.audio = None

    def recordAudio(self):
        self.audio = self.recording.rec(frames=self.seconds * self.samplerate, samplerate=self.samplerate, channels=1, dtype='float32', blocking=self.block)


    def stopRec(self):
        self.recording.stop()

    def getAudio(self):
        return self.audio


#sd.playrec(recording, samplerate=samplerate, channels=1, dtype='float32', blocking=block)