"""Read microphone volume without saving audio."""
import numpy as np
import sounddevice as sd

level = 0.0
stream = None


def audio_callback(indata, frames, time_info, status):
    """Calculate the current microphone sound level."""

    global level

    # Square each audio sample
    squared_samples = indata ** 2

    # Calculate the average of the squared samples
    mean_square = np.mean(squared_samples)

    # Calculate the root mean square (RMS)
    level = float(np.sqrt(mean_square))


def start():
    """Start listening to the default microphone."""

    global stream, level

    # Prevent multiple microphone streams from opening
    if stream is not None:
        return

    level = 0.0

    # Create a microphone input stream
    new_stream = sd.InputStream(
        channels=1,
        dtype='float32',
        callback=audio_callback
    )

    # Close the stream if it fails to start
    try:
        new_stream.start()
    except Exception:
        new_stream.close()
        raise

    stream = new_stream


def stop():
    """Close the microphone stream and reset the sound level."""

    global stream, level

    # Only close the stream if one exists
    if stream is not None:
        stream.close()
        stream = None

    level = 0.0
