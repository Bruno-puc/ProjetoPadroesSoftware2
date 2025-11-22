# karaokemax/main.py
"""
Padrões implementados:
 - Singleton (AudioEngine)
 - Factory Method (SongFactory)
 - Adapter (StreamingServiceAdapter)
 - Observer (Player event subscription)
"""

from __future__ import annotations
from typing import List, Protocol, Callable, Any
from threading import Lock
import time
import uuid

# =========================
# Observer (Comportamental)
# =========================
class EventListener(Protocol):
    def update(self, event: str, payload: Any) -> None:
        ...

class Observable:
    def __init__(self):
        self._listeners: List[EventListener] = []

    def subscribe(self, listener: EventListener) -> None:
        self._listeners.append(listener)

    def unsubscribe(self, listener: EventListener) -> None:
        self._listeners.remove(listener)

    def _notify(self, event: str, payload: Any = None) -> None:
        for l in list(self._listeners):
            try:
                l.update(event, payload)
            except Exception as e:
                print(f"[Observable] listener error: {e}")

# =========================
# Singleton (Criacional)
# =========================
class AudioEngine:
    """
    Singleton responsible for low-level audio operations.
    Justificativa: evita múltiplas instâncias que poderiam disputar hardware/recursos.
    """
    _instance = None
    _lock = Lock()

    def __init__(self):
        if AudioEngine._instance is not None:
            raise RuntimeError("Use AudioEngine.get_instance()")
        self._volume = 0.8  # default

    @classmethod
    def get_instance(cls) -> "AudioEngine":
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = AudioEngine()
        return cls._instance

    def play(self, song_uri: str) -> None:
        # In a real app we'd access an audio library; here we simulate.
        print(f"[AudioEngine] Playing: {song_uri} (volume={self._volume})")

    def stop(self) -> None:
        print("[AudioEngine] Stop playback")

    def set_volume(self, v: float) -> None:
        self._volume = max(0.0, min(1.0, v))
        print(f"[AudioEngine] Volume set to {self._volume}")

# =========================
# Song domain objects
# =========================
class Song(Protocol):
    id: str
    title: str
    artist: str

    def uri(self) -> str:
        ...

class SongLocal:
    def __init__(self, title: str, artist: str, file_path: str):
        self.id = str(uuid.uuid4())
        self.title = title
        self.artist = artist
        self.file_path = file_path

    def uri(self) -> str:
        return f"file://{self.file_path}"

class SongRemote:
    def __init__(self, title: str, artist: str, url: str):
        self.id = str(uuid.uuid4())
        self.title = title
        self.artist = artist
        self.url = url

    def uri(self) -> str:
        return self.url

class SongStream:
    def __init__(self, title: str, artist: str, stream_id: str):
        self.id = str(uuid.uuid4())
        self.title = title
        self.artist = artist
        self.stream_id = stream_id

    def uri(self) -> str:
        return f"stream://{self.stream_id}"

# =========================
# Factory Method (Criacional)
# =========================
class SongFactory:
    """
    Encapsula a criação de diferentes tipos de Song.
    Permite adicionar novos tipos sem modificar quem consome Song.
    """
    @staticmethod
    def create_local(title: str, artist: str, file_path: str) -> SongLocal:
        return SongLocal(title, artist, file_path)

    @staticmethod
    def create_remote(title: str, artist: str, url: str) -> SongRemote:
        return SongRemote(title, artist, url)

    @staticmethod
    def create_stream(title: str, artist: str, stream_id: str) -> SongStream:
        return SongStream(title, artist, stream_id)

# =========================
# Adapter (Estrutural)
# =========================
# Imagine uma biblioteca externa que fornece um objeto Track com métodos diferentes.
class ThirdPartyTrack:
    def __init__(self, uid: str, name: str, author: str):
        self.uid = uid
        self.name = name
        self.author = author

    def get_playback_url(self) -> str:
        return f"https://thirdparty.example/track/{self.uid}"

class ThirdPartyStreamingService:
    def search(self, query: str) -> List[ThirdPartyTrack]:
        # mock search
        return [ThirdPartyTrack("t1", f"{query} (live)", "Artist X")]

# Adapter para a interface interna de Song / SongSource
class StreamingServiceAdapter:
    def __init__(self, service: ThirdPartyStreamingService):
        self._service = service

    def find_songs(self, query: str) -> List[SongRemote]:
        tracks = self._service.search(query)
        return [SongRemote(t.name, t.author, t.get_playback_url()) for t in tracks]

# =========================
# Player (usa Observer)
# =========================
class Player(Observable):
    def __init__(self):
        super().__init__()
        self._engine = AudioEngine.get_instance()
        self._current: Song | None = None
        self._playing = False

    def play(self, song: Song) -> None:
        self._current = song
        self._engine.play(song.uri())
        self._playing = True
        self._notify("play", {"song_id": song.id, "title": song.title})
        # Simulate playback ending after 1s for demo
        time.sleep(0.5)
        self._notify("finish", {"song_id": song.id, "title": song.title})
        self._playing = False

    def stop(self) -> None:
        self._engine.stop()
        self._playing = False
        self._notify("stop", None)

# Example listeners
class Logger:
    def update(self, event: str, payload: Any) -> None:
        print(f"[Logger] Event: {event} - {payload}")

class UINotifier:
    def update(self, event: str, payload: Any) -> None:
        if event == "play":
            print(f"[UI] Now playing: {payload['title']}")
        elif event == "finish":
            print("[UI] Song finished")

# =========================
# Main - demonstração
# =========================
def demo():
    print("=== KaraokeMax demo ===")
    # Factory: criar músicas
    local = SongFactory.create_local("Minha Musica", "Eu", "/music/minha.mp3")
    remote = SongFactory.create_remote("Hit Remoto", "Banda", "https://music.example/hit.mp3")

    # Adapter: buscar em serviço externo
    svc = ThirdPartyStreamingService()
    adapter = StreamingServiceAdapter(svc)
    found = adapter.find_songs("love")
    stream_song = found[0] if found else SongFactory.create_stream("Streamed", "Artist", "s1")

    # Player e Observers
    player = Player()
    logger = Logger()
    ui = UINotifier()
    player.subscribe(logger)
    player.subscribe(ui)

    # Play songs
    player.play(local)
    player.play(remote)
    player.play(stream_song)

if __name__ == "__main__":
    demo()
