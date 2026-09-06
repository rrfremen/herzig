"""Coordinator for Herzig"""

# built-in
import importlib
from pathlib import Path
import logging

# external
from PySide6.QtWidgets import QMainWindow

# internal
from herzig.extensions.extension_base import ExtensionBase
from herzig.common.config import load_config


class Coordinator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('herzig')

        self.extensions = {}

        # logger
        self.logger = logging.getLogger(__name__)
        self.logger.info('Coordinator starting')

        # load local config
        self.config = load_config(Path(__file__).parent)

        self._find_extensions()
        self._setup_ui()

    def _find_extensions(self):
        extensions_dir = Path(__file__).parent.parent / 'extensions'
        enabled_extensions = self.config.get('extensions', [])

        for folder in extensions_dir.iterdir():
            # skip non-directories and any extras (starting with _)
            if not folder.is_dir() or folder.name.startswith('_'):
                continue

            # only get extensions explicitly listed in coordinator's config file
            if folder.name not in enabled_extensions:
                self.logger.debug(f'skipping disabled extension: {folder.name}')
                continue

            try:
                module = importlib.import_module(f'herzig.extensions.{folder.name}.{folder.name}')
                # only looks for extension with the same name as its folder and the class should have a capitalized alphabet in the beginning - otherwise ignored
                cls = getattr(module, folder.name.capitalize())
                if not issubclass(cls, ExtensionBase):
                    raise Exception(f'Extension {folder.name} is not a subclass of ExtensionBase')
                extension = cls()
                self.extensions[folder.name] = extension
                self.logger.info(f'loaded extension: {folder.name}')
            except Exception as e:
                self.logger.error(f'failed to load extension: {folder.name}: {e}')

    def _setup_ui(self):
        from .ui.coordinator_ui import Ui_coordinator
        self.ui = Ui_coordinator()
        self.ui.setupUi(self)
