from agio_launcher.application import application
from agio_launcher.plugins import base_application


class HoudiniApplicationPlugin(base_application.ApplicationPlugin):
    """Main Houdini application plugin"""
    name = 'houdini_app'
    app_name = 'houdini'
    app_group = 'houdini'
    app_mode = 'default'
    icon = 'houdini/houdini.png'
    bin_path = 'bin/houdinifx'


class HoudiniApplicationPyhonModePlugin(HoudiniApplicationPlugin):
    """Shell mode plugin"""
    name = 'houdini_pyhon_app'
    app_mode = 'python'
    icon = 'houdini/hython.png'
    bin_path = 'bin/hython'
