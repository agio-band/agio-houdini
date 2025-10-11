from pathlib import Path

from agio.core.events import subscribe
from agio_launcher.application.application import AApplication


@subscribe('agio_launcher.application.before_start')
def on_before_houdini_started(event, payload):
    hou_path = Path(__file__).joinpath('../../hou_path').resolve()
    if hou_path.exists():
        app: AApplication = payload['app']
        app.ctx.append_env_path('HOUDINI_PATH', str(hou_path))
