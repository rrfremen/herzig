"""Application entry point."""

# built-in
import sys

# external
from PySide6.QtWidgets import QApplication

# internal
from herzig.tools.ui_builder import UIBuilder
from herzig.coordinator.coordinator import Coordinator
from herzig.common.logger import initiate_logger


def launch_app():
    # compile UI files to readable python files
    result = UIBuilder().compile_all()
    for ui_file, error in result['failed']:
        print(f'{ui_file}: {error}')

    # logger
    logger = initiate_logger()
    logger.info('herzig starting')

    app = QApplication(sys.argv)
    coordinator = Coordinator()
    coordinator.show()

    sys.exit(app.exec())
