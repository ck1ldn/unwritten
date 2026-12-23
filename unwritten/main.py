"""Unwritten: a local, single-user creative coding prototype."""
from pathlib import Path
from nicegui import app, ui
import microphone
from text_effects import breeze

THRESHOLD = 0.01
listening = False
releasing = False
loud_checks = 0

ui.add_css(Path(__file__).with_name('styles.css').read_text(encoding='utf-8'))



ui.colors(primary='#52634D')

with ui.column().classes(
    'w-full max-w-2xl mx-auto items-center gap-4 app-container'
):

    # Title
    ui.label('Unwritten.').classes('app-title')

    ui.label(
        'A fleeting space for your thoughts.'
    ).classes('app-subtitle')

    # Writing area
    thought = ui.textarea(
        placeholder='Whatever is on your mind...',
        value=''
    ).props(
        'borderless autogrow autocomplete=off '
        'spellcheck=false maxlength=500'
    ).classes('w-full writing-area')



    # Status message
    status = ui.label(
        'Write it down. When you’re ready, let it go.'
    ).classes('status-message')

    # Controls
    with ui.row().classes('justify-center gap-4'):

        mic_button = ui.button(
            'Enable microphone',
            icon='mic',
            on_click=lambda: toggle_microphone()
        ).props('rounded unelevated no-caps')

        release_button = ui.button(
            'Let it go',
            on_click=lambda: begin_release()
        ).props('rounded outline no-caps')

    # Microphone settings
    with ui.column().classes(
        'w-full gap-2 microphone-settings'
    ):
        ui.label('Microphone level').classes('text-xs')

        meter = ui.linear_progress(
            value=0
        ).classes('w-full')

        ui.label('Sensitivity').classes('text-xs')

        sensitivity = ui.slider(
            min=0.01,
            max=0.30,
            step=0.01,
            value=THRESHOLD
        ).props('label-always').classes('w-full')

    # Footer
    ui.label(
        'Nothing is intentionally saved.'
    ).classes('app-footer')



def toggle_microphone():
    global listening, loud_checks
    if listening:
        stop_listening()
        status.set_text('Microphone off.')
        return
    try:
        microphone.start()
    except Exception:
        status.set_text('Microphone unavailable. Check permissions or use Let it go.')
        return
    listening = True
    loud_checks = 0
    mic_button.set_text('Disable microphone')
    status.set_text('Blow gently towards your microphone.')


def stop_listening():
    global listening, loud_checks
    microphone.stop()
    listening = False
    loud_checks = 0
    meter.set_value(0)
    mic_button.set_text('Enable microphone')


def begin_release():
    """Start releasing the user's text."""

    global releasing

    if releasing or not thought.value.strip():
        return

    stop_listening()
    releasing = True

    thought.disable()
    mic_button.disable()
    release_button.disable()

    status.set_text('Letting go…')


def finish_release():
    """Reset the application after the text disappears."""

    global releasing

    thought.set_value('')
    thought.enable()

    mic_button.enable()
    release_button.enable()

    releasing = False

    status.set_text('Begin again, whenever you are ready.')

def update():
    """Update the text effect or monitor microphone input."""

    global loud_checks

    # Gradually remove characters
    if releasing:
        thought.set_value(breeze(thought.value))

        if not thought.value.strip():
            finish_release()

    # Monitor microphone input
    elif listening:
        meter.set_value(
            min(1.0, microphone.level / sensitivity.value)
        )

        if microphone.level >= sensitivity.value and thought.value.strip():
            loud_checks += 1
        else:
            loud_checks = 0

        if loud_checks >= 3:
            begin_release()


ui.timer(0.10, update)
app.on_shutdown(microphone.stop)
if __name__ == '__main__':
    ui.run(host='127.0.0.1', port=8080, reload=False, title='Unwritten')
