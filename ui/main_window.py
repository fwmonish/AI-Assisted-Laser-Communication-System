from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QTextEdit,
    QLabel,
    QComboBox,
    QHBoxLayout,
)

from PySide6.QtCore import Qt
from datetime import datetime
from PySide6.QtGui import QPixmap
from PySide6.QtGui import QIcon
from ui.transcriber_thread import TranscriberThread
from core.exporter import Exporter


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowIcon(
        QIcon("assets/icon.ico")
        )
        
        self.thread = None
        self.exporter = Exporter()

        self.setWindowTitle("AI-Assisted Laser Communication System")
        self.resize(1300, 800)

        self.setStyleSheet("""
            QWidget {
                background-color: #111827;
                color: white;
                font-size: 14px;
            }

            QLabel {
                font-size: 16px;
                font-weight: bold;
            }

            QPushButton {
                border: none;
                border-radius: 10px;
                padding: 12px;
                font-size: 15px;
                font-weight: bold;
            }

            QComboBox {
                background-color: #1f2937;
                border-radius: 8px;
                padding: 8px;
            }

            QTextEdit {
                background-color: #1f2937;
                border-radius: 12px;
                padding: 12px;
                font-size: 15px;
            }
        """)

        layout = QVBoxLayout()

        logo = QLabel()

        logo.setPixmap(
        QPixmap("assets/logo.png").scaled(
        100,
        100,
        Qt.KeepAspectRatio,
        Qt.SmoothTransformation
            )
        )

        logo.setAlignment(Qt.AlignCenter)

        layout.addWidget(logo)

        # ---------------- TITLE ----------------

        title = QLabel(
            "AI-Assisted Laser Communication System\n"
            "Real-Time Speech Recognition & Translation"
        )

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
        font-size: 22px;
        font-weight: bold;
        color: white;
        """)
        layout.addWidget(title)

        # ---------------- TOP ROW ----------------

        top_row = QHBoxLayout()

        self.language_box = QComboBox()

        self.language_box.addItems([
            "Hindi (HI)",
            "Kannada (KN)",
            "Spanish (ES)",
            "French (FR)",
            "German (DE)",
            "Japanese (JA)"
        ])

        top_row.addWidget(self.language_box)

        self.start_btn = QPushButton("▶ Start")

        self.start_btn.setStyleSheet("""
            background-color: #16a34a;
            border-radius: 10px;
            padding: 12px;
            font-size: 15px;
            font-weight: bold;
        """)

        self.start_btn.clicked.connect(self.toggle_transcription)

        top_row.addWidget(self.start_btn)

        self.export_btn = QPushButton("💾 Export")

        self.export_btn.setStyleSheet("""
            background-color: #2563eb;
            border-radius: 10px;
            padding: 12px;
            font-size: 15px;
            font-weight: bold;
        """)

        self.export_btn.clicked.connect(self.export_session)

        top_row.addWidget(self.export_btn)

        layout.addLayout(top_row)

        # ---------------- STATUS ----------------

        self.status_label = QLabel("🔴 Stopped")

        self.status_label.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.status_label)

        # ---------------- LANGUAGES ----------------

        langs = QLabel(
            "Supported Languages: Hindi • Kannada • Spanish • French • German • Japanese"
        )

        langs.setAlignment(Qt.AlignCenter)

        langs.setStyleSheet("""
            color: #9ca3af;
            font-size: 13px;
            padding-bottom: 5px;
        """)

        layout.addWidget(langs)

        # ---------------- PANELS ----------------

        panel_layout = QHBoxLayout()

        # LEFT PANEL

        left_layout = QVBoxLayout()

        left_layout.addWidget(QLabel("Original Speech"))

        self.original_box = QTextEdit()

        self.original_box.setReadOnly(True)

        self.original_box.setPlaceholderText(
            "Original speech transcription will appear here..."
        )

        left_layout.addWidget(self.original_box)

        # RIGHT PANEL

        right_layout = QVBoxLayout()

        right_layout.addWidget(QLabel("Translation"))

        self.translation_box = QTextEdit()

        self.translation_box.setReadOnly(True)

        self.translation_box.setPlaceholderText(
            "Translated output will appear here..."
        )

        right_layout.addWidget(self.translation_box)

        panel_layout.addLayout(left_layout)
        panel_layout.addLayout(right_layout)

        layout.addLayout(panel_layout)

        # ---------------- FOOTER ----------------

        footer = QLabel(
            "AssemblyAI u3-rt-pro | Deep Translator | PySide6"
        )

        footer.setAlignment(Qt.AlignCenter)

        footer.setStyleSheet("""
            color: #9ca3af;
            font-size: 12px;
            padding: 8px;
        """)

        layout.addWidget(footer)

        self.setLayout(layout)

    # ---------------- EXPORT ----------------

    def export_session(self):

        path = self.exporter.save()

        self.status_label.setText(f"💾 Exported: {path}")

    # ---------------- START / STOP ----------------

    def toggle_transcription(self):

        if self.thread is None:

            selected_lang = self.language_box.currentText()

            LANG_MAP = {
                "Hindi (HI)": "hi",
                "Kannada (KN)": "kn",
                "Spanish (ES)": "es",
                "French (FR)": "fr",
                "German (DE)": "de",
                "Japanese (JA)": "ja"
            }

            lang_code = LANG_MAP[selected_lang]

            self.thread = TranscriberThread(lang_code)

            self.thread.text_received.connect(self.process_text)

            self.thread.start()

            self.status_label.setText("🟢 Listening...")

            self.start_btn.setText("■ Stop")

            self.start_btn.setStyleSheet("""
                background-color: #dc2626;
                border-radius: 10px;
                padding: 12px;
                font-size: 15px;
                font-weight: bold;
            """)

        else:

            self.thread.stop()

            self.thread = None

            self.status_label.setText("🔴 Stopped")

            self.start_btn.setText("▶ Start")

            self.start_btn.setStyleSheet("""
                background-color: #16a34a;
                border-radius: 10px;
                padding: 12px;
                font-size: 15px;
                font-weight: bold;
            """)

    # ---------------- PROCESS TEXT ----------------

    def process_text(self, data):

        parts = data.split("|||")

        if len(parts) != 2:
            return

        original, translated = parts

        timestamp = datetime.now().strftime("%H:%M:%S")

        self.original_box.append(
            f"[{timestamp}] {original}"
        )

        self.translation_box.append(
            f"[{timestamp}] {translated}"
        )

        self.exporter.add(
            original,
            translated,
            self.language_box.currentText()
        )

        self.original_box.verticalScrollBar().setValue(
            self.original_box.verticalScrollBar().maximum()
        )

        self.translation_box.verticalScrollBar().setValue(
            self.translation_box.verticalScrollBar().maximum()
        )