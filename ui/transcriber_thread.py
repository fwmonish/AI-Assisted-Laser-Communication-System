from PySide6.QtCore import QThread, Signal
from core.transcriber import LiveTranscriber


class TranscriberThread(QThread):
    """
    Runs AssemblyAI streaming in a separate thread
    and safely sends text to UI.
    """

    text_received = Signal(str)
    translation_received = Signal(str)  # (future use for Step 3)

    def __init__(self, target_language="hi"):
        super().__init__()
        self.target_language = target_language
        self.transcriber = None
        self._running = False

    def run(self):
        self._running = True

        self.transcriber = LiveTranscriber(
            on_text=self.handle_text,
            target_language=self.target_language
    )

        self.transcriber.start()

    def handle_text(self, text):
        """
        Safe bridge between backend → UI
        """
        if not self._running:
            return

        text = text.strip()

        if not text:
            return

        self.text_received.emit(text)

    def stop(self):
        """
        Clean shutdown (IMPORTANT to avoid ghost mic issues)
        """
        self._running = False

        if self.transcriber:
            try:
                self.transcriber.stop()
            except Exception:
                pass

        self.quit()
        self.wait()