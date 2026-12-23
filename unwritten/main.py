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


ui.colors(primary='#52634D')

ui.query('body').style(
    'background: #F5F2EA; color: #384538'
)

with ui.column().classes(
    'w-full max-w-2xl mx-auto items-center gap-4'
).style('padding: 64px 24px'):

    # Title
    ui.label('Unwritten.').style(
        'font-family: Georgia; font-size: 64px; '
        'letter-spacing: -3px; line-height: 1.1'
    )

    ui.label('A fleeting space for your thoughts.').style(
        'font-family: Georgia; font-style: italic; '
        'font-size: 18px; color: #788275'
    )

    # Writing area
    thought = ui.textarea(
        placeholder='Whatever is on your mind...',
        value=''
    ).props(
        'borderless autogrow autocomplete=off '
        'spellcheck=false maxlength=500 '
        'input-style="font-family: Georgia; '
        'font-size: 22px; line-height: 1.6; '
        'min-height: 200px"'
    ).classes('w-full').style(
        'margin-top: 30px; border-bottom: 1px solid #C7CDBF'
    )

    # Animation area
    animation_area = ui.element('div').classes('w-full').style(
        'font-family: Georgia; font-size: 22px; '
        'line-height: 1.6; min-height: 200px; '
        'margin-top: 30px'
    )

    animation_area.set_visibility(False)

    # Status message
    status = ui.label(
        'Write it down. When you’re ready, let it go.'
    ).style('color: #788275; font-size: 14px')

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
    with ui.column().classes('w-full gap-2').style(
        'margin-top: 24px; color: #788275'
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
    ui.label('Nothing is intentionally saved.').style(
        'font-size: 12px; color: #788275; margin-top: 24px'
    )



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
