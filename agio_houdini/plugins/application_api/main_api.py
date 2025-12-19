import os

from agio.core.plugins.application_main_api_base import MainAppAPIBase


class HoudiniMainAPI(MainAppAPIBase):
    name = 'houdini_main_api'

    def get_py_executable(self):
        return f"{os.getenv('HFS')}/bin/hython{self.exec_ext}"
