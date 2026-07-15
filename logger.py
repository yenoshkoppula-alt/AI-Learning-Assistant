import csv
import os
from datetime import datetime

FILE_NAME = "data/emotion_logs.csv"

def log_data(user_input, emotion, confidence, ai_response):
    print("Logger function called")
    os.makedirs("data", exist_ok=True)

    file_exists = os.path.isfile(FILE_NAME)

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "User Input",
                "Emotion",
                "Confidence",
                "AI Guidance"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            user_input,
            emotion,
            confidence,
            ai_response
        ])