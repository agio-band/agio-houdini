import logging
import os
from pathlib import Path

from agio.core.plugins import base_app_launcher_plugin as bp
from agio.tools.launching import LaunchContext

logger = logging.getLogger(__name__)


class HoudiniApplicationPlugin(bp.DccApplicationPlugin):
    """Main Houdini application plugin with default mode"""
    name = 'houdini_app'
    # application attrs
    app_name = 'houdini'
    app_groups = {'houdini'}
    app_mode = 'default'
    app_icon = 'houdini/icons/houdini.png'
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

    def _get_builtin_python_executable(self, install_dir: str|Path, **kwargs) -> str:
        py_exec = (
            next(Path(install_dir).rglob('python*/bin/python*'), None)  # linux
            or
            next(Path(install_dir).rglob('python*/python*'), None) # windows
        )
        if not py_exec:
            raise FileNotFoundError('Houdini built in python executable not found')
        return str(self._add_executable_extension(py_exec))

    def get_executable_path(self, install_dir: str|Path, version: str, **kwargs) -> str:
        if kwargs.pop('_for_venv', False):
            venv_executable =  self._get_builtin_python_executable(install_dir, version=version, **kwargs)
            logger.debug(f'Houdini venv executable: {venv_executable}')
            return venv_executable
        return None


class HoudiniApplicationPythonModePlugin(HoudiniApplicationPlugin):
    """Shell mode plugin"""
    name = 'houdini_pyhon_app'

    app_mode = 'python'
    app_icon = 'core/icons/python.png'
    app_groups = {'houdini', 'python', 'shell'}
    app_executable_file = 'bin/hython'
    console_required = True


class HoudiniApplicationPythonInstallModePlugin(HoudiniApplicationPythonModePlugin):
    """Special app for installing virtualenv"""
    name = 'houdini_pyhon_install_app'
    app_mode = 'venv'
    app_executable_file = 'python/bin/python'
    app_icon = 'core/icons/python.png'
    hidden = True

    def get_executable_path(self, install_dir: str|Path, version: str, **kwargs) -> str:
        return self._get_builtin_python_executable(install_dir, version=version, **kwargs)
