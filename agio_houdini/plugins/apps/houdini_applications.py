import os

from agio.core.plugins import base_app_launcher_plugin as bp
from agio.tools.launching import LaunchContext


class HoudiniApplicationPlugin(bp.DccApplicationPlugin):
    """Main Houdini application plugin with default mode"""
    name = 'houdini_app'
    # application attrs
    app_name = 'houdini'
    app_groups = {'houdini'}
    app_mode = 'default'
    app_icon = 'houdini/houdini.png'
    app_executable_file = 'bin/houdinifx'

    def on_before_startup(self, context: LaunchContext):
        # fix HOUDINI_PATH
        hou_path = context.envs.get('HOUDINI_PATH')
        if hou_path:
            hou_path_list = hou_path.split(os.pathsep)
            if '&' in hou_path_list:
                hou_path_list.remove('&')
            hou_path_list.append('&')
            context.append_envs(HOUDINI_PATH=os.pathsep.join(hou_path_list))


class HoudiniApplicationPyhonModePlugin(HoudiniApplicationPlugin):
    """Shell mode plugin"""
    name = 'houdini_pyhon_app'

    app_mode = 'python'
    app_icon = 'houdini/hython.png'
    app_groups = {'houdini', 'shell'}
    app_executable_file = 'bin/hython'


class HoudiniApplicationPythonInstallModePlugin(HoudiniApplicationPyhonModePlugin):
    """Special app for installing virtualenv"""
    name = 'houdini_pyhon_install_app'
    app_mode = 'venv'
    app_executable_file = 'python/bin/python'
