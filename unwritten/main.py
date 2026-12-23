"""Unwritten — a fleeting space for your thoughts.

A creative coding application that uses microphone input
or a button to gradually make text disappear.

Designed for codebar's 30 Days of Python programme.
"""
from pathlib import Path
from nicegui import app, ui
import microphone
from text_effects import breeze

# Application settings
DEFAULT_THRESHOLD = 0.01
REQUIRED_LOUD_CHECKS = 3
UPDATE_INTERVAL = 0.10

# Application state
is_listening = False
is_releasing = False
loud_sound_count = 0

# Locate the stylesheet
css_path = Path(__file__).with_name('styles.css')
# Read the stylesheet
css_content = css_path.read_text(encoding='utf-8')
# Apply the stylesheet
ui.add_css(css_content)



ui.colors(primary='#52634D')

with ui.column().classes(
    'w-full max-w-2xl mx-auto items-center gap-4 app-container'
):

    # Title
    title = ui.label('Unwritten.')
    title.classes('app-title')

    # Subtitle
    subtitle = ui.label('A fleeting space for your thoughts.')
    subtitle.classes('app-subtitle')

    # Writing area
    thought = ui.textarea(
        placeholder='Whatever is on your mind...',
        value=''
    )

    thought.props(
        'borderless autogrow autocomplete=off '
        'spellcheck=false maxlength=500'
    )
    thought.classes('w-full writing-area')
    
    # Status message
    status = ui.label(
        'Write it down. When you’re ready, let it go.'
    )
    status.classes('status-message')

    # Controls
    with ui.row().classes('justify-center gap-4'):

        # Create the microphone button
        mic_button = ui.button(
            'Enable microphone',
            icon='mic'
        )

        mic_button.props('rounded unelevated no-caps')
     
        release_button = ui.button('Let it go')

        release_button.props('rounded outline no-caps')

    # Microphone settings
    with ui.column().classes(
        'w-full gap-2 microphone-settings'
    ):

        # Microphone level
        level_label = ui.label('Microphone level')
        level_label.classes('text-xs')

        meter = ui.linear_progress(value=0)
        meter.classes('w-full')

        # Sensitivity
        sensitivity_label = ui.label('Sensitivity')
        sensitivity_label.classes('text-xs')

        sensitivity = ui.slider(
            min=0.01,
            max=0.30,
            step=0.01,
            value=DEFAULT_THRESHOLD
        )

        sensitivity.props('label-always')
        sensitivity.classes('w-full')

    # Footer
    footer = ui.label('Nothing is intentionally saved.')
    footer.classes('app-footer')



def toggle_microphone():
    """Turn microphone listening on or off."""
    global is_listening, loud_sound_count
    if is_listening:
        stop_listening()
        status.set_text('Microphone off.')
        return
    try:
        microphone.start()
    except Exception:
        status.set_text('Microphone unavailable. Check permissions or use Let it go.')
        return
    is_listening = True
    loud_sound_count = 0
    mic_button.set_text('Disable microphone')
    status.set_text('Blow gently towards your microphone.')


def stop_listening():
    """Stop the microphone and reset the sound meter."""
    global is_listening, loud_sound_count
    microphone.stop()
    is_listening = False
    loud_sound_count = 0
    meter.set_value(0)
    mic_button.set_text('Enable microphone')


def begin_release():
    """Start the Breeze effect and disable user input."""

    global is_releasing

    if is_releasing:
        return

    if thought.value.strip() == "":
        return

    stop_listening()
    is_releasing = True

    thought.disable()
    mic_button.disable()
    release_button.disable()

    status.set_text('Letting go…')


def finish_release():
    """Reset the application after the text disappears."""

    global is_releasing

    thought.set_value('')
    thought.enable()

    mic_button.enable()
    release_button.enable()

    is_releasing = False

    status.set_text('Begin again, whenever you are ready.')

def update():
    """Remove characters or check the microphone sound level."""

    global loud_sound_count

    # Gradually remove characters
    if is_releasing:

        current_text = thought.value
        updated_text = breeze(current_text)

        thought.set_value(updated_text)

        if updated_text.strip() == "":
            finish_release()

    # Monitor microphone input
    elif is_listening:

        sound_level = microphone.level
        threshold = sensitivity.value

        # Calculate the microphone meter level
        meter_value = sound_level / threshold

        # Prevent the meter from exceeding 100%
        if meter_value > 1.0:
            meter_value = 1.0

        meter.set_value(meter_value)

        # Check whether the user has entered text
        has_text = thought.value.strip() != ""

        # Count consecutive loud sounds
        if sound_level >= threshold and has_text:
            loud_sound_count += 1
        else:
            loud_sound_count = 0

        # Trigger the Breeze effect
        if loud_sound_count >= REQUIRED_LOUD_CHECKS:
            begin_release()


# Connect buttons to their functions
mic_button.on_click(toggle_microphone)
release_button.on_click(begin_release)

ui.timer(UPDATE_INTERVAL, update)
app.on_shutdown(microphone.stop)
if __name__ == '__main__':
    ui.run(host='127.0.0.1', port=8080, reload=False, title='Unwritten')
