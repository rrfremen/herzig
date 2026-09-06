"""Coordinator for Herzig"""

# built-in
from pathlib import Path

# external
from PySide6.QtWidgets import QMainWindow

# internal
from herzig.common.config import load_config


class Coordinator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Herzig")

        # load local config
        self.config = load_config(Path(__file__).parent)

        self._find_extensions()
        self._setup_ui()

    def _setup_ui(self):
        from .ui.coordinator_ui import Ui_coordinator
        self.ui = Ui_coordinator()
        self.ui.setupUi(self)

    def _find_extensions(self):
        pass
