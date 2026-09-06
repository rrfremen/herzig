"""Streamer module"""

# built-in

# external

# internal
from herzig.extensions.extension_base import ExtensionBase
from herzig.extensions.streamer.ui.streamer_ui import Ui_widget_streamer


class Streamer(ExtensionBase, Ui_widget_streamer):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        self.logger.info('streamer starting')
