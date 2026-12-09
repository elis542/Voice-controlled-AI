import numpy as np

from faster_whisper import WhisperModel

model = WhisperModel( 
    "base",
    device="CUDA", #device="cpu / CUDA"
    compute_type="float16" #compute_type = "int8 / float16"
)

def transcribe_audio(data):
    audio = np.asarray(data, dtype=np.float32).flatten()

    segments, info = model.transcribe(
        audio,
        language="sv",
        beam_size=5,
    )
    segments = list(segments)

    transcription = ""

    for segment in segments:
        transcription = transcription + segment.text

    return transcription