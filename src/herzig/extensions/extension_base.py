"""Base class for extensions"""

# built-in
import logging

# external
from PySide6.QtWidgets import QWidget


class ExtensionBase(QWidget):
    """Base class for extensions"""
    def __init__(self, parent=None):
        super().__init__(parent)

        # initiate logger
        self.logger = logging.getLogger(type(self).__module__)

    def _setup_ui(self):
        raise NotImplementedError

    def reset(self):
        """reset all functionalities within extension"""
        raise NotImplementedError