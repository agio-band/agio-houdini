from functools import partial

from agio.core.events import emit
from agio_houdini.lib import hip_lifespan_events
import hou


if hou.isUIAvailable():
    import hdefereval
    # on houdini started
    hou.hipFile.addEventCallback(hip_lifespan_events.scene_event_callback)
    # initial file events
    hdefereval.executeDeferred(partial(emit, 'core.app.started'))
    hdefereval.executeDeferred(partial(emit, 'core.app.before_new_file', payload=dict(on_startup=True)))
    hdefereval.executeDeferred(partial(emit, 'core.app.new_file', payload=dict(on_startup=True)))
else:
    emit('core.app.started')
    emit('core.app.before_new_file', payload=dict(on_startup=True))
    emit('core.app.new_file', payload=dict(on_startup=True))
