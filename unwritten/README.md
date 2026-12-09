# Unwritten (working title)
A fleeting space for your thoughts. Local single-user prototype for Creative Coding with Python.

## Windows / VS Code
Open this folder in VS Code. In its terminal run:

    py -3.12 -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt
    .venv\Scripts\python.exe main.py

Open http://127.0.0.1:8080 if the browser does not open automatically.
On macOS/Linux use python3 -m venv .venv and .venv/bin/python instead; Linux may require the system PortAudio library.

## Test
1. Type fictional text and press Let it go. Characters should disappear progressively.
2. Type again, enable microphone, and blow gently towards it (do not blow moisture directly into the hardware).
3. If nothing happens, lower the threshold slider; if ordinary noises trigger it, raise the threshold.
4. The microphone automatically turns off when release begins. Stop the server with Ctrl+C.

The meter shows the current volume relative to the threshold. This is volume detection, not a blow classifier. Three consecutive timer checks above threshold trigger deletion. The text effect randomly removes characters; actual flying particles are a later enhancement.

No intentional text or audio storage, but text is transmitted over localhost to the Python process; this is not secure erasure. Use fictional text for tests. Run locally, not on a public server. Keep one browser tab open. Microphone is shared at process level; stop the server when finished.

## Files
- main.py: interface, controls and application logic
- microphone.py: audio capture and intensity
- text_effects.py: random character removal
- requirements.txt: dependencies
