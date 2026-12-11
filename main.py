import sys
from pathlib import Path
from PySide6.QtCore import QTimer
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)
from audio_engine import AudioEngine
from ui_widgets import SampleRowWidget


class SoundboardWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Prefab Soundboard")
        self.resize(520, 640)

        self.engine = AudioEngine()
        self.row_widgets: list[SampleRowWidget] = []

        self._setup_ui()
        self._setup_timer()

    def _setup_ui(self) -> None:
        self.setStyleSheet("QMainWindow { background-color: #1E1E1E; }")

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(10)

        # Barra superior: Abrir carpeta y Stop All
        top_bar = QHBoxLayout()

        self.btn_open = QPushButton("Abrir Carpeta")
        self.btn_open.setMinimumHeight(36)
        self.btn_open.setStyleSheet(
            "QPushButton { background-color: #2563EB; color: white; padding: 0 14px; border-radius: 4px; font-weight: bold; }"
        )
        self.btn_open.clicked.connect(self._select_folder)

        self.lbl_folder = QLabel("Ninguna carpeta cargada")
        self.lbl_folder.setStyleSheet("color: #A1A1AA; padding-left: 6px;")

        self.btn_stop_all = QPushButton("STOP ALL")
        self.btn_stop_all.setMinimumHeight(36)
        self.btn_stop_all.setStyleSheet(
            "QPushButton { background-color: #DC2626; color: white; padding: 0 14px; border-radius: 4px; font-weight: bold; }"
        )
        self.btn_stop_all.pressed.connect(self._stop_all)

        top_bar.addWidget(self.btn_open)
        top_bar.addWidget(self.lbl_folder, stretch=1)
        top_bar.addWidget(self.btn_stop_all)
        main_layout.addLayout(top_bar)

        # Lista con scroll para los samples
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("QScrollArea { border: none; background-color: transparent; }")

        self.list_container = QWidget()
        self.list_container.setStyleSheet("background-color: transparent;")
        self.list_layout = QVBoxLayout(self.list_container)
        self.list_layout.setContentsMargins(0, 0, 0, 0)
        self.list_layout.setSpacing(6)
        self.list_layout.addStretch()

        self.scroll_area.setWidget(self.list_container)
        main_layout.addWidget(self.scroll_area)

    def _setup_timer(self) -> None:
        # Polling ligero en el hilo de la UI para apagar los indicadores cuando un audio termina
        self.ui_timer = QTimer(self)
        self.ui_timer.setInterval(50)
        self.ui_timer.timeout.connect(self._refresh_rows)
        self.ui_timer.start()

    def _select_folder(self) -> None:
        folder_str = QFileDialog.getExistingDirectory(self, "Seleccionar carpeta de audios")
        if not folder_str:
            return

        folder = Path(folder_str)
        self.lbl_folder.setText(folder.name)
        self._populate_samples(folder)

    def _populate_samples(self, folder: Path) -> None:
        # Limpia widgets anteriores
        for widget in self.row_widgets:
            self.list_layout.removeWidget(widget)
            widget.deleteLater()
        self.row_widgets.clear()

        slots = self.engine.load_folder(folder)

        for slot in slots:
            row = SampleRowWidget(slot)
            # Inserta antes del stretch final
            self.list_layout.insertWidget(self.list_layout.count() - 1, row)
            self.row_widgets.append(row)

    def _stop_all(self) -> None:
        self.engine.stop_all()
        self._refresh_rows()

    def _refresh_rows(self) -> None:
        for row in self.row_widgets:
            row.refresh_state()

    def closeEvent(self, event: QCloseEvent) -> None:
        self.ui_timer.stop()
        self.engine.shutdown()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SoundboardWindow()
    window.show()
    sys.exit(app.exec())
