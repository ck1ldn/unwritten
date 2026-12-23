"""Unwritten: a local, single-user creative coding prototype."""
from nicegui import app, ui
import microphone
from text_effects import drift

THRESHOLD = 0.01
listening = False
releasing = False
loud_checks = 0

ui.add_css('''
    .drift-letter {
        display: inline-block;
        white-space: pre;
        animation: drift-away 1.5s ease-out forwards;
    }

    @keyframes drift-away {
        from {
            opacity: 1;
            transform: translate(0, 0);
        }

        to {
            opacity: 0;
            transform: translate(50px, -80px);
        }
    }
''')

ui.colors(primary='#52634d')
ui.query('body').style('background: #f4f0e7; color: #364236')
with ui.column().classes('w-full max-w-xl mx-auto items-center gap-5').style('padding: 70px 20px'):
    ui.label('Unwritten.').style('font-family: Georgia; font-size: 64px; line-height: 1.1')
    ui.label('A fleeting space for your thoughts.').style('font-family: Georgia; font-style: italic; font-size: 18px')
    thought = ui.textarea(placeholder='What is on your mind?', value='').props(
        'borderless autogrow autocomplete=off spellcheck=false maxlength=500 input-style="white-space: pre-wrap; font-family: Georgia; font-size: 22px; min-height: 160px"'
    ).classes('w-full').style('border-bottom: 1px solid #b5bdad')
    animation_area = ui.element('div').classes('w-full').style(
        'font-family: Georgia; font-size: 22px; min-height: 160px'
    )

    animation_area.set_visibility(False)
    status = ui.label('Write something, then enable the microphone.')
    ui.label('Microphone level / trigger threshold').classes('text-xs')
    meter = ui.linear_progress(value=0).classes('w-full')
    sensitivity = ui.slider(min=0.01, max=0.30, step=0.01, value=THRESHOLD).props('label-always').classes('w-full')
    with ui.row().classes('justify-center'):
        mic_button = ui.button('Enable microphone', on_click=lambda: toggle_microphone())
        release_button = ui.button('Let it go', on_click=lambda: begin_release()).props('outline')
    ui.label('Local prototype · No intentional text or audio storage').classes('text-xs')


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
    global releasing

    if releasing or not thought.value.strip():
        return

    stop_listening()
    releasing = True

    text = thought.value

    thought.set_value('')
    thought.set_visibility(False)

    mic_button.disable()
    release_button.disable()

    status.set_text('Letting go…')

    animation_area.set_visibility(True)

    with animation_area:
        drift(text)

    ui.timer(4, finish_release, once=True)

def finish_release():
    global releasing

    animation_area.clear()
    animation_area.set_visibility(False)

    thought.set_visibility(True)

    mic_button.enable()
    release_button.enable()

    releasing = False

    status.set_text('Begin again, whenever you are ready.')

def update():
    global loud_checks

    if listening and not releasing:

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
