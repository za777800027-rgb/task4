import cohere
import speech_recognition as sr
import pyttsx3

API_KEY = "qHdxI4tXx5FyKyHIbtk5CQwD7D35lcgm0eWGcYnN"
MODEL_NAME = "command-a-03-2025"

co = cohere.ClientV2(api_key=API_KEY)
recognizer = sr.Recognizer()
engine = pyttsx3.init()

print(" تحدث الآن...")

with sr.Microphone() as source:
    recognizer.adjust_for_ambient_noise(source)
    audio = recognizer.listen(source)

try:
    user_text = recognizer.recognize_google(audio, language="ar‑SA")
    print(f"user: {user_text}")

    response = co.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": user_text}
        ]
    )

    ai_text = response.message.content[0].text
    print(f"ai: {ai_text}")

    engine.say(ai_text)
    engine.runAndWait()

except sr.UnknownValueError:
    print(" لم أتمكن من فهم الصوت حاول مرة أخرى.")
except Exception as e:
    print(f"حدث خطأ: {e}")
