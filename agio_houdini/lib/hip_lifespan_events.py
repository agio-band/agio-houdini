from agio.core.events import emit


def scene_event_callback(event_type, **kwargs):
    import hou

    if event_type == hou.hipFileEventType.BeforeClear:
        # on before new hip created
        emit('core.app.before_new_file')
    elif event_type == hou.hipFileEventType.AfterClear:
        # new hip created
        emit('core.app.new_file')
    elif event_type == hou.hipFileEventType.BeforeLoad:
        # on before hip opened
        emit('core.app.before_file_load')
    elif event_type == hou.hipFileEventType.AfterLoad:
        # on after hip loaded
        emit('core.app.file_loaded')
    elif event_type == hou.hipFileEventType.BeforeSave:
        # on before save hip
        emit('core.app.before_file_save')
    elif event_type == hou.hipFileEventType.AfterSave:
        # on after hip saved
        emit('core.app.file_saved')
    elif event_type == hou.hipFileEventType.BeforeQuit:
        # on before exit
        emit('core.app.before_exit')


