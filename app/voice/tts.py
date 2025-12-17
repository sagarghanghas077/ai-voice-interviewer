import pyttsx3
import threading

_engine = None

def _init_engine():
    global _engine
    if _engine is None:
        engine = pyttsx3.init()
        engine.setProperty("rate", 175)   # speaking speed
        engine.setProperty("volume", 1.0)
        _engine = engine
    return _engine


def speak(text: str):
    """
    Speak text asynchronously so UI does not freeze
    """
    def _speak():
        engine = _init_engine()
        engine.say(text)
        engine.runAndWait()

    thread = threading.Thread(target=_speak, daemon=True)
    thread.start()
