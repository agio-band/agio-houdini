from pathlib import Path

from agio.apps.launcher import AApplicationLauncher
from agio.core.events import subscribe, AEvent


@subscribe('agio_core.application.before_start')
def on_before_houdini_started(event: AEvent):
    hou_path = Path(__file__).joinpath('../../hou_path').resolve()
    if hou_path.exists():
        app: AApplicationLauncher = event.payload['app']
        app.ctx.append_env_path('HOUDINI_PATH', str(hou_path))
