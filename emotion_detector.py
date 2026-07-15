from transformers import pipeline

# Load emotion detection model only once
emotion_pipeline = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=1
)

def detect_emotion(text):
    result = emotion_pipeline(text)[0][0]

    return {
        "emotion": result["label"],
        "confidence": round(result["score"] * 100, 2)
    }