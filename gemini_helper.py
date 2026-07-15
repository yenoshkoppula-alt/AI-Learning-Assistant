def get_ai_guidance(user_input, emotion):
    prompt = f"""
You are an AI Learning Assistant.

The student is feeling: {emotion}

Student message:
{user_input}

Give:
1. A short motivational response.
2. One practical study suggestion.
3. Keep the response under 120 words.
"""

    try:
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt
        )
        return response.text

    except Exception as e:
        print(f"Gemini Error: {e}")

        return f"""
⚠️ Live Gemini AI is currently unavailable.

Reason:
{str(e)}

━━━━━━━━━━━━━━━━━━━━

📚 Fallback Study Guidance

🌟 Stay positive! You're making progress.

• Break your study into 25-minute sessions.
• Focus on one topic at a time.
• Take regular short breaks.
• Revise your notes before ending today's study.

━━━━━━━━━━━━━━━━━━━━

Note:
This application is designed to use Google's Gemini API for personalized guidance.
When the API is unavailable (permissions, quota, or service issues), the system automatically switches to a built-in fallback response to ensure uninterrupted user experience.
"""