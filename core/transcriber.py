import numpy as np
import sounddevice as sd
import queue
import time
import threading

from assemblyai.streaming.v3 import (
    StreamingClient,
    StreamingClientOptions,
    StreamingParameters,
    StreamingEvents,
)

from deep_translator import GoogleTranslator


class LiveTranscriber:

    def __init__(self, on_text, target_language):
        self.on_text = on_text
        self.target_language = target_language

        self.API_KEY = "YOUR_ASSEMBLYAI_API_KEY"  # Replace with your AssemblyAI API key

        self.audio_queue = queue.Queue()
        self.running = False

        self.last_text = ""
        self.last_time = 0

        self.client = StreamingClient(
            StreamingClientOptions(api_key=self.API_KEY)
        )

        self.client.on(StreamingEvents.Turn, self.on_turn)

        self.stream_thread = None

    # AUDIO
    def audio_callback(self, indata, frames, time_info, status):
        if self.running:
            self.audio_queue.put(indata.copy())

    # FILTER
    def is_valid(self, text: str) -> bool:
        text = text.strip()

        if len(text) < 3:
            return False

        if text == self.last_text:
            return False

        if time.time() - self.last_time < 1.0:
            return False

        self.last_text = text
        self.last_time = time.time()

        return True

    # TRANSLATE
    def translate(self, text: str) -> str:
        try:
            return GoogleTranslator(
                source="auto",
                target=self.target_language
            ).translate(text)
        except:
            return text

    # EVENT
    def on_turn(self, client, event):
        if not event.end_of_turn:
            return

        text = event.transcript.strip()

        if not self.is_valid(text):
            return

        translated = self.translate(text)

        self.on_text(f"{text}|||{translated}")

    # STREAM LOOP
    def _stream_loop(self):
        CHUNK_TARGET = 3200
        buffer = []

        with sd.InputStream(
            samplerate=16000,
            channels=1,
            dtype="int16",
            callback=self.audio_callback
        ):
            while self.running:
                try:
                    data = self.audio_queue.get(timeout=0.5)
                except:
                    continue

                buffer.append(data)

                audio_block = np.concatenate(buffer, axis=0)

                if len(audio_block) >= CHUNK_TARGET:
                    try:
                        self.client.stream(audio_block.tobytes())
                    except:
                        pass
                    buffer = []

    # START
    def start(self):
        self.running = True

        self.client.connect(
            StreamingParameters(
                sample_rate=16000,
                speech_model="u3-rt-pro",
                keyterms_prompt=["hello", "name", "engineering", "friend"]
            )
        )

        self.stream_thread = threading.Thread(
            target=self._stream_loop,
            daemon=True
        )
        self.stream_thread.start()

    # STOP (FIXED SAFE STOP)
    def stop(self):
        self.running = False

        try:
            self.client.close()
        except:
            pass

        # clear queue safely
        while not self.audio_queue.empty():
            try:
                self.audio_queue.get_nowait()
            except:
                break

        self.stream_thread = None