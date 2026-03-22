from __future__ import annotations

from pathlib import Path
from typing import Generator

import hou

from agio.core import chips
from agio_pipe.base_classes.publish_scene import PublishSceneBase
from agio_houdini.chips.publish_scene.houdini_export_container import HoudiniExportContainer


@chips.register('publish_scene', 'default')
class HoudiniPublishScene(PublishSceneBase):
    export_container_class = HoudiniExportContainer

    def load(self, file: str|Path) -> None:
        hou.hipFile.load(str(file), ignore_load_warnings=True)

    def save(self, file: str) -> str:
        file = Path(file).expanduser()
        file.parent.mkdir(parents=True, exist_ok=True)
        hou.hipFile.save(str(file), save_to_recent_files=False)
        return file.as_posix()

    def remove_container(self, container_id: str) -> None:
        for node in hou.node('/out').allSubChildren():
            if node.type().name() == 'null':
                parm = node.parm('agio_id')
                if parm:
                    node.destroy()

    def iter_containers(self) -> Generator[HoudiniExportContainer, None, None]:
        for node in hou.node('/out').allSubChildren():
            if node.type().name() == 'null' and node.parm('agio_id'):
                yield HoudiniExportContainer(node)
