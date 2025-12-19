import os

from agio_launcher.application import application
from agio_launcher.plugins import base_application_plugin


class HoudiniApplicationPlugin(base_application_plugin.ApplicationPlugin):
    """Main Houdini application plugin"""
    name = 'houdini_app'
    app_name = 'houdini'
    app_group = 'houdini'
    app_mode = 'default'
    icon = 'houdini/houdini.png'
    bin_path = 'bin/houdinifx'

    def on_before_startup(self, app: application.AApplication):
        # fix HOUDINI_PATH
        hou_path = app.ctx.envs.get('HOUDINI_PATH')
        if hou_path:
            hou_path_list = hou_path.split(os.pathsep)
            if '&' in hou_path_list:
                hou_path_list.remove('&')
            hou_path_list.append('&')
            app.ctx.append_envs(HOUDINI_PATH=os.pathsep.join(hou_path_list))


class HoudiniApplicationPyhonModePlugin(HoudiniApplicationPlugin):
    """Shell mode plugin"""
    name = 'houdini_pyhon_app'
    app_mode = 'python'
    icon = 'houdini/hython.png'
    bin_path = 'bin/hython'
    app_mode_label = 'Hython Shell'
