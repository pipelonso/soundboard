from pathlib import Path
import pygame


class SampleSlot:
    """Representa un archivo de audio precargado en RAM con su canal dedicado."""

    def __init__(self, file_path: Path, channel_index: int) -> None:
        self.file_path: Path = file_path
        self.name: str = file_path.stem
        self.sound: pygame.mixer.Sound = pygame.mixer.Sound(str(file_path))
        self.channel: pygame.mixer.Channel = pygame.mixer.Channel(channel_index)
        self.loop: bool = False

    def play(self) -> None:
        loops: int = -1 if self.loop else 0
        self.channel.play(self.sound, loops=loops)

    def stop(self) -> None:
        self.channel.stop()

    def set_loop(self, enabled: bool) -> None:
        self.loop = enabled
        # Si ya está sonando, reinicia con el nuevo modo de bucle
        if self.is_playing():
            self.play()

    def is_playing(self) -> bool:
        return self.channel.get_busy()


class AudioEngine:
    """Motor de mezcla basado en SDL2_mixer."""

    SUPPORTED_EXTENSIONS: tuple[str, ...] = (".wav", ".ogg", ".mp3", ".flac")

    def __init__(self) -> None:
        # Buffer de 512 samples para baja latencia en PipeWire/ALSA
        pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
        pygame.mixer.init()
        self.slots: list[SampleSlot] = []

    def load_folder(self, folder: Path) -> list[SampleSlot]:
        self.stop_all()
        self.slots.clear()

        audio_files: list[Path] = sorted(
            f for f in folder.iterdir()
            if f.is_file() and f.suffix.lower() in self.SUPPORTED_EXTENSIONS
        )

        # Ajusta dinámicamente el número de canales al total de archivos
        pygame.mixer.set_num_channels(max(len(audio_files), 8))

        for index, file_path in enumerate(audio_files):
            try:
                slot = SampleSlot(file_path=file_path, channel_index=index)
                self.slots.append(slot)
            except pygame.error as exc:
                print(f"[Error cargando {file_path.name}]: {exc}")

        return self.slots

    def stop_all(self) -> None:
        pygame.mixer.stop()

    def shutdown(self) -> None:
        self.stop_all()
        pygame.mixer.quit()
