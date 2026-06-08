from __future__ import annotations

import json
from typing import Any
from uuid import uuid4
import hou

from agio_pipe.base_classes.export_container import ExportContainerBase
from agio.core.entities.product import AProduct
from agio.core.entities.task import ATask


class HoudiniExportContainer(ExportContainerBase):

    @classmethod
    def create_scene_object(cls, name: str, container_id: str = None) -> Any:
        node = cls._create_houdini_node(name)
        container_id = container_id or str(uuid4().hex)
        node.parm('agio_id').set(str(container_id))
        return node

    def validate(self, data: dict) -> None:
        pass

    @property
    def name(self):
        return self.scene_object.name()

    @property
    def id(self):
        id_value = self.scene_object.parm('agio_id').eval().strip()
        if not id_value:
            id_value = uuid4().hex
            self.set_id(id_value)
        return id_value

    def set_id(self, value):
        self.scene_object.parm('agio_id').set(str(value))

    def add_source(self, value: str):
        sources = self.get_sources()
        if value not in sources:
            sources.append(value)
        self.set_sources(sources)

    def remove_source(self, value: str):
        sources = self.get_sources()
        if value in sources:
            sources.remove(value)
        self.set_sources(sources)

    def get_sources(self):
        sources = []
        for parm in self.scene_object.parm('src').multiParmInstances():
            sources.append(parm.eval().strip())
        return sources

    def set_sources(self, values: list[str]):
        self.scene_object.parm('src').set(len(values))
        for i, parm in enumerate(self.scene_object.parm('src').multiParmInstances()):
            parm.set(values[i])

    def set_product(self, product: AProduct):
        self.scene_object.parm('product_id').set(str(product.id))

    def get_product(self) -> AProduct|None:
        product_id = self.scene_object.parm('product_id').eval().strip()
        if product_id:
            product = AProduct(product_id)
            return product
        else:
            raise ValueError('Product ID or Type name must be provided')

    def get_dependencies(self):
        return [] # TODO

    def set_task(self, task: ATask):
        self.scene_object.parm('task_id').set(str(task.id))

    def get_task(self) -> ATask|None:
        task_id = self.scene_object.parm('task_id').eval().strip()
        if task_id:
            return  ATask(task_id)
        return None

    def set_options(self, options: dict):
        self.scene_object.parm('options').set(json.dumps(options, indent=2))

    def get_options(self) -> dict:
        options = self.scene_object.parm('options').eval().strip()
        if options:
            return json.loads(options)
        else:
            return {}

    @classmethod
    def _create_houdini_node(cls, name: str) -> hou.Node:
        hou_parent = hou.node('/out')

        hou_node = hou_parent.createNode(
            "null", name, run_init_scripts=False, load_contents=True, exact_type_name=True)
        hou_node.move(hou.Vector2(-2.35712, 1.181402))
        hou_node.bypass(False)
        hou_node.hide(False)
        hou_node.setLocked(False)
        hou_node.setSelected(True)

        hou_parm_template_group = hou.ParmTemplateGroup()
        # id
        id_parm = hou.StringParmTemplate("agio_id", "ID", 1, default_value="")
        hou_parm_template_group.append(id_parm)
        # task id
        task_parm = hou.StringParmTemplate("task_id", "Task ID", 1, default_value="")
        hou_parm_template_group.append(task_parm)

        # product id
        product_parm = hou.StringParmTemplate("product_id", "Product ID", 1, default_value="")
        hou_parm_template_group.append(product_parm)

        # sources
        src_parm = hou.FolderParmTemplate("src", "Sources", folder_type=hou.folderType.MultiparmBlock, default_value=0)
        item_arm = hou.StringParmTemplate("src2_#", "Source Item", 1, default_value=([""]))
        src_parm.addParmTemplate(item_arm)
        hou_parm_template_group.append(src_parm)

        # options
        options_parm = hou.StringParmTemplate("options", "Publish Options", 1, default_value=([""]),
                                                   naming_scheme=hou.parmNamingScheme.Base1,
                                                   string_type=hou.stringParmType.Regular,
                                                   item_generator_script_language=hou.scriptLanguage.Python)
        options_parm.setTags(
            {"editor": "1", "editorlang": "python", "editorlines": "14-40", "script_callback_language": "python"})
        hou_parm_template_group.append(options_parm)
        # apply
        hou_node.setParmTemplateGroup(hou_parm_template_group)
        cls._decorate_node(hou_node)
        return hou_node
        # return hou.node(hou_node.path())

    @classmethod
    def _decorate_node(cls, node: hou.Node):
        node.setUserData("nodeshape", "pointy")
        node.setColor(hou.Color([0.451, 0.369, 0.796]))