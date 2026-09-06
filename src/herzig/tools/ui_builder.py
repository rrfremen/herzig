"""Description: Compile .ui files to _ui.py using pyside6-uic."""

# built-in
import os
import tempfile
from pathlib import Path
import subprocess

__all__ = ['UIBuilder']

_PACKAGE_ROOT = Path(__file__).resolve().parent.parent

_UI_SEARCH_PATHS = (
    ('coordinator/ui', False),
    ('extensions/*/ui', True)
)

class UIBuilder:
    @staticmethod
    def _find_ui_files() -> list[Path]:
        ui_files = []
        for pattern, recursive in _UI_SEARCH_PATHS:
            if recursive:
                ui_files.extend(_PACKAGE_ROOT.glob(f'{pattern}/**/*.ui'))
            else:
                ui_files.extend(_PACKAGE_ROOT.glob(f'{pattern}/*.ui'))
        return sorted(ui_files)

    @staticmethod
    def _output_path(ui_file: Path) -> Path:
        return ui_file.with_name(ui_file.stem + '_ui.py')

    @staticmethod
    def _is_stale(ui_file: Path, out_file: Path) -> bool:
        if not out_file.exists():
            return True
        return os.path.getmtime(ui_file) > os.path.getmtime(out_file)

    @staticmethod
    def _ensure_pyside6():
        try:
            import PySide6
        except ImportError:
            raise RuntimeError('PySide6 not installed. Install it: pip install PySide6')

    @staticmethod
    def _compile_one(ui_file: Path, out_file: Path) -> None:
        fd, tmp_path = tempfile.mkstemp(suffix='.py', dir=out_file.parent)
        os.close(fd)
        try:
            subprocess.run(
                ['pyside6-uic', '-o', tmp_path, str(ui_file)],
                check=True,
                capture_output=True,
                text=True
            )
            os.replace(tmp_path, out_file)
        except BaseException:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
            raise

    def compile_all(self, force: bool = False) -> dict:
        self._ensure_pyside6()
        result = {'compiled': [], 'skipped': [], 'failed': []}
        for ui_file in self._find_ui_files():
            out_file = self._output_path(ui_file)

            if not force and not self._is_stale(ui_file, out_file):
                result['skipped'].append(ui_file)
                continue

            try:
                self._compile_one(ui_file, out_file)
                result['compiled'].append(ui_file)
            except subprocess.CalledProcessError as e:
                error = e.stderr.strip() or str(e)
                result['failed'].append((ui_file, error))
        print(
            'UI FILES: '
            f'Compiled: {len(result["compiled"])} '
            f'Skipped: {len(result["skipped"])} '
            f'Failed: {len(result["failed"])}'
        )
        return result

    def clean_all(self) -> list[Path]:
        removed = []
        for ui_file in self._find_ui_files():
            out_file = self._output_path(ui_file)
            if out_file.exists():
                out_file.unlink()
                removed.append(out_file)
        print(f'Removed: {len(removed)}')
        return removed