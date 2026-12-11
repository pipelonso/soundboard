from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSizePolicy,
    QWidget,
)
from audio_engine import SampleSlot


class SampleRowWidget(QFrame):
    """Fila individual de control para un SampleSlot."""

    def __init__(self, slot: SampleSlot, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.slot: SampleSlot = slot
        self._was_playing: bool = False
        self._setup_ui()

    def _setup_ui(self) -> None:
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setStyleSheet(
            "SampleRowWidget { background-color: #252526; border-radius: 6px; }"
        )

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 6, 10, 6)
        layout.setSpacing(8)

        # Botón principal de disparo (usa pressed para respuesta inmediata)
        self.btn_play = QPushButton(f"▶  {self.slot.name}")
        self.btn_play.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
        )
        self.btn_play.setMinimumHeight(36)
        self.btn_play.setStyleSheet(self._play_button_style(active=False))
        self.btn_play.pressed.connect(self._on_play_pressed)

        # Botón de Bucle (Toggle)
        self.btn_loop = QPushButton("Loop")
        self.btn_loop.setCheckable(True)
        self.btn_loop.setFixedSize(64, 36)
        self.btn_loop.setStyleSheet(
            """
            QPushButton { background-color: #333337; color: #CCCCCC; border-radius: 4px; }
            QPushButton:checked { background-color: #D97706; color: #FFFFFF; font-weight: bold; }
            """
        )
        self.btn_loop.toggled.connect(self._on_loop_toggled)

        # Botón de Parada individual
        self.btn_stop = QPushButton("■")
        self.btn_stop.setFixedSize(40, 36)
        self.btn_stop.setStyleSheet(
            """
            QPushButton { background-color: #333337; color: #F87171; border-radius: 4px; font-weight: bold; }
            QPushButton:pressed { background-color: #991B1B; color: #FFFFFF; }
            """
        )
        self.btn_stop.pressed.connect(self._on_stop_pressed)

        layout.addWidget(self.btn_play)
        layout.addWidget(self.btn_loop)
        layout.addWidget(self.btn_stop)

    def _on_play_pressed(self) -> None:
        self.slot.play()
        self.refresh_state()

    def _on_loop_toggled(self, checked: bool) -> None:
        self.slot.set_loop(checked)
        self.refresh_state()

    def _on_stop_pressed(self) -> None:
        self.slot.stop()
        self.refresh_state()

    def refresh_state(self) -> None:
        """Sincroniza el color del botón con el estado real del canal de audio."""
        playing: bool = self.slot.is_playing()
        if playing != self._was_playing:
            self._was_playing = playing
            self.btn_play.setStyleSheet(self._play_button_style(active=playing))

    @staticmethod
    def _play_button_style(active: bool) -> str:
        if active:
            return (
                "QPushButton { background-color: #059669; color: #FFFFFF; "
                "text-align: left; padding-left: 12px; border-radius: 4px; font-weight: bold; }"
            )
        return (
            "QPushButton { background-color: #2D2D30; color: #E4E4E7; "
            "text-align: left; padding-left: 12px; border-radius: 4px; }"
            "QPushButton:hover { background-color: #3E3E42; }"
        )
