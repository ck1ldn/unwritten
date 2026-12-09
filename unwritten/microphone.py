"""Read microphone volume without saving audio."""
import numpy as np
import sounddevice as sd

level = 0.0
stream = None


def audio_callback(indata, frames, time_info, status):
    global level
    # Root mean square: a measure of audio intensity.
    level = float(np.sqrt(np.mean(indata ** 2)))


def start():
    global stream, level
    if stream is not None:
        return
    level = 0.0
    new_stream = sd.InputStream(channels=1, dtype='float32',
                                callback=audio_callback)
    try:
        new_stream.start()
    except Exception:
        new_stream.close()
        raise
    stream = new_stream


def stop():
    global stream, level
    if stream is not None:
        stream.close()
        stream = None
    level = 0.0
