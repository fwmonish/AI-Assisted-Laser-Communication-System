import os
from datetime import datetime


class Exporter:

    def __init__(self):
        self.data = []

    def add(self, original, translated, lang="unknown"):
        timestamp = datetime.now().strftime("%H:%M:%S")

        self.data.append({
            "time": timestamp,
            "original": original,
            "translated": translated,
            "lang": lang
        })

    def save(self):
        # Create exports folder if it doesn't exist
        os.makedirs("exports", exist_ok=True)

        # Generate unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"exports/session_{timestamp}.txt"

        # Save all collected data
        with open(filename, "w", encoding="utf-8") as f:
            f.write("Time | Original | Translated | Language\n")
            f.write("-" * 80 + "\n")

            for item in self.data:
                f.write(
                    f"{item['time']} | "
                    f"{item['original']} | "
                    f"{item['translated']} | "
                    f"{item['lang']}\n"
                )

        return filename