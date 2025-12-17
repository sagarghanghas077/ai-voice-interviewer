import whisper
import os

# Load model once (VERY IMPORTANT for speed)
_model = None

def load_whisper():
    global _model
    if _model is None:
        _model = whisper.load_model("base")
    return _model


def speech_to_text(audio_path: str) -> str:
    """
    Convert speech audio to text using Whisper
    """
    model = load_whisper()

    result = model.transcribe(
        audio_path,
        fp16=False,   # CPU-safe
        language="en"
    )

    return result["text"].strip()
