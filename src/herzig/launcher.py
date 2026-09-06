"""Application entry point."""

# built-in
import sys

# external
from PySide6.QtWidgets import QApplication

# internal
from herzig.tools.build_ui import BuildUI
from herzig.coordinator.coordinator import Coordinator


def launch_app():
    result = BuildUI().compile_all()
    for ui_file, error in result['failed']:
        print(f'{ui_file}: {error}')
    app = QApplication(sys.argv)
    coordinator = Coordinator()
    coordinator.show()

    sys.exit(app.exec())
