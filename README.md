# Unwritten

*A fleeting space for your thoughts.*

Type a sentence, blow gently towards your microphone and watch the letters disappear from left to right. You can also click **Let it go** to start the same effect.

Unwritten is a creative coding project for **codebar’s 30 Days of Python**. This repository contains the completed application. You’ll use Python to build a browser interface, respond to sound and turn a string-slicing exercise into an animation called **Breeze**.

## Run it locally

You’ll need Python 3.12, a browser and a terminal. A microphone is optional. The app runs on your computer and is designed for one person using one browser tab.

Download and extract the project ZIP or clone the repository. In VS Code, open the **outer folder** containing the `unwritten` folder. Choose **Terminal → New Terminal**. The commands below all start from that outer folder, also called the repository root.

### Windows (Command Prompt)

Run each line in order. The first creates a virtual environment, the second installs the project’s libraries and the third starts the app.

```cmd
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r unwritten\requirements.txt
.venv\Scripts\python.exe unwritten\main.py
```

### macOS or Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r unwritten/requirements.txt
.venv/bin/python unwritten/main.py
```

These commands use the Python interpreter inside `.venv` directly, so you can skip the activation step. On Linux, you may also need to install the PortAudio system library.

### Open, stop and restart

Open [Unwritten in your browser](http://127.0.0.1:8080) if it doesn’t open automatically. Keep the terminal running while you use the app. NiceGUI supplies the local server.

To stop the server, click inside its terminal and press **Ctrl+C**. Closing the browser tab can leave the server running. To start again, run only the last command for your operating system. Restart the server after saving changes to the code or stylesheet.

## Try it

1. Type `Hello world` and click **Let it go**. Watch the letters disappear one at a time. When the writing area resets, you can type again.
2. Enter a second sentence and click **Enable microphone**. Grant microphone access if your operating system asks.
3. Watch the meter as you blow gently towards your computer’s default microphone. Once Breeze starts, the microphone switches off and the effect runs to completion.

The slider sets the sound threshold. **A lower number makes the trigger more sensitive.** Start at `0.01`. If ordinary conversation triggers Breeze, increase the threshold. The app responds to sustained volume, so speech and other sounds can also trigger it.

**Privacy:** Use fictional text while testing. The app processes text and microphone levels locally and does not deliberately save your writing or record audio to a file. Clearing the writing area does not guarantee secure erasure. Disable the microphone or stop the server when you finish.

## Explore the Python

Start with `breeze()` in `unwritten/text_effects.py`. Each call finds the first non-whitespace character and replaces it with a space. What do you predict the third call will return?

```python
breeze("Hello")  # " ello"
breeze(" ello")  # "  llo"
breeze("  llo")  # "   lo"
```

Follow the **Let it go** button in `main.py` to see how a single change becomes an animation. The button calls `begin_release()`. A timer calls `update()` every 0.1 seconds. During release, each update passes the latest text to `breeze()`. When only whitespace remains, `finish_release()` clears the field and enables the controls again.

The microphone provides a second way to call the same function. SoundDevice sends batches of audio samples to `audio_callback()`. NumPy calculates a single sound level for each batch. With text in the field, three consecutive checks at or above the threshold start Breeze. A quieter check resets the count.

### Create → Configure → Style → Connect

Look for this pattern in the NiceGUI code. Each component uses the steps it needs.

| Step | Example from Unwritten | What it does |
| --- | --- | --- |
| Create | `release_button = ui.button('Let it go')` | Creates a button and gives it a name in Python. |
| Configure | `release_button.props('rounded outline no-caps')` | Sets the button’s appearance using NiceGUI properties. |
| Style | `title.classes('app-title')` | Applies the title style defined in the supplied CSS. |
| Connect | `release_button.on_click(begin_release)` | Gives NiceGUI a function to call when someone clicks. |

Try explaining why `begin_release` has no parentheses in the last example. What would happen if you wrote `begin_release()` instead?

### Project files

| File inside `unwritten/` | What to look for |
| --- | --- |
| `main.py` | NiceGUI components, callbacks, application state and the timer |
| `text_effects.py` | Strings, slicing, loops, `enumerate()` and early returns |
| `microphone.py` | Audio input, NumPy calculations and closing the microphone stream |
| `styles.css` | Supplied colours, typography and spacing |
| `requirements.txt` | Python packages installed by pip |

## Troubleshooting

| What you see | What to try |
| --- | --- |
| Python can’t find `main.py` or `requirements.txt` | Run `dir` on Windows or `ls` on macOS/Linux. If you see `main.py` directly, move up one level with `cd ..`. Check that you can see the `unwritten` folder. |
| Your terminal shows `>>>` | You’re in the Python interactive shell. Type `exit()` before running terminal commands. |
| `FileNotFoundError` mentions `styles.css` | Check that the file is called `styles.css` with an **s** and sits beside `main.py`. |
| Port 8080 is in use or Windows reports error 10048 | Find the terminal running the previous copy of Unwritten and press **Ctrl+C** there. Then start the app once. |
| The meter stays still | Check microphone permissions and the default input in your computer’s sound settings. If you’re wearing headphones, try the laptop microphone. |
| The microphone won’t start | Use **Let it go**. If the app fails before the page opens, check that the dependencies are installed and that SoundDevice can load PortAudio. |
| A long sentence takes a while to disappear | Breeze removes about ten visible characters per second. Try a short phrase for a quick demonstration. |
