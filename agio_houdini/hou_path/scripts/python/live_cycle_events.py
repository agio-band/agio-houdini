import atexit

from agio.core.events import emit, callback, AEvent


@atexit.register
def on_before_exit():
    emit('launcher.app.before_exit')


# @callback('launcher.app.*')
# def on_launcher_app(event: AEvent):
#     print('Launcher callback', event.name)

# on scene opened
# TODO
# on scene saved
# TODO
# on new session
# TODO
# on new file
# TODO



emit('launcher.app.started')

