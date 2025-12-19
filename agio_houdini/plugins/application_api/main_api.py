import os

from agio.core.plugins.base_application_main_api import MainAppAPIBase


class HoudiniMainAPI(MainAppAPIBase):
    name = 'houdini_main_api'

    def get_py_executable(self):
        return f"{os.getenv('HFS')}/bin/hython{self.exec_ext}"
