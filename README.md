# 🧠 AI Learning Assistant

An AI-powered learning assistant that detects a student's emotion from text input and provides personalized study guidance.

## 🚀 Features

- 😊 Emotion Detection using NLP
- 📊 Confidence Score Display
- 🤖 AI-Based Study Guidance (Gemini API)
- 🔄 Automatic fallback guidance if the AI service is unavailable
- 🌙 Clean Dark-Themed Interface
- ⚡ Built with Streamlit

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Transformers (Hugging Face)
- PyTorch
- python-dotenv

## 📂 Project Structure

AI-Learning-Assistant/
│── app.py
│── emotion_detector.py
│── gemini_helper.py
│── dashboard.py
│── logger.py
│── requirements.txt
## ▶️ Installation

1. Clone the repository

git clone https://github.com/yenoshkoppula-alt/AI-Learning-Assistant
2. Install dependencies

pip install -r requirements.txt
3. Create a .env file

GEMINI_API_KEY=YOUR_API_KEY
4. Run the application

streamlit run app.py
## 📖 How It Works

1. User enters a message describing their feelings or learning problem.
2. The application predicts the user's emotion.
3. The confidence score is displayed.
4. The system requests personalized guidance from Gemini AI.
5. If the Gemini API is unavailable, the application automatically displays fallback study guidance.

## 📸 Demo

- Emotion Detection
- Confidence Score
- Personalized AI Guidance
- Automatic Fallback Response

## 👨‍💻 Developed By

AI Learning Assistant Project

Submitted as an academic mini project.
