"""Base class for extensions"""

# built-in
from abc import ABC, abstractmethod

# external
from PySide6.QtWidgets import QWidget


class ExtensionBase(QWidget, ABC):
    """Base class for extensions"""
    def __init__(self, parent=None):
        super().__init__(parent)
