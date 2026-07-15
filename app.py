import streamlit as st
from emotion_detector import detect_emotion
from gemini_helper import get_ai_guidance
from logger import log_data
# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Learning Assistant",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# Title
# -----------------------------
st.title("🤖 AI Learning Assistant")

st.markdown("""
### Welcome 👋

This AI Learning Assistant detects your emotions and provides personalized learning guidance using Artificial Intelligence.
""")

# -----------------------------
# User Input
# -----------------------------
user_input = st.text_area(
    "Describe your learning problem or how you're feeling:",
    height=180,
    placeholder="Example: I'm feeling stressed because I failed my exam."
)

# -----------------------------
# Analyze Button
# -----------------------------
if st.button("Analyze Emotion"):
    if user_input.strip() == "":
        st.warning("⚠ Please enter some text.")
    else:
        emotion = detect_emotion(user_input)
        
        ai_response = get_ai_guidance(
            user_input,
            emotion["emotion"]
        )
        log_data(
            user_input,
            emotion["emotion"],
            emotion["confidence"],
            ai_response
        )
        st.success("✅ Analysis Completed!")

        st.subheader("Emotion Analysis")
        st.write(f"**Detected Emotion:** {emotion['emotion']}")
        st.write(f"**Confidence:** {emotion['confidence']}%")

        st.subheader("Your Input")
        st.info(user_input)
        
        st.subheader("🤖 AI Guidance")
        st.success(ai_response)