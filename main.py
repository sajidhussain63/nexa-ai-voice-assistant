# import required modules
import speech_recognition as sr   # use sr as a short name for speech_recognition
import webbrowser                 # webbrowser is a built-in Python module
import pyttsx3                    # used for text-to-speech conversion
import requests                   # used to send API requests
import os


# ----------------------------
# Setup
# ----------------------------
WAKE_WORD = "nexa"
api_key = os.getenv("HUGGINGFACE_API_KEY")
AI_URL = "https://router.huggingface.co/v1/chat/completions"

# create a recognizer object for speech input
recognizer = sr.Recognizer()
# initialize the text-to-speech engine
engine = pyttsx3.init()


WEBSITES = {
    "google": "https://google.com",
    "facebook": "https://facebook.com",
    "youtube": "https://youtube.com",
    "linkedin": "https://linkedin.com"
}


# ----------------------------
# Voice Output
# ----------------------------
def speak(text: str) -> None:
    """Convert text to speech."""
    print(f"Nexa: {text}")
    engine.say(text)
    engine.runAndWait()


# ----------------------------
# AI Processing
# ----------------------------
def ai_process(command: str) -> None:
    """Send command to AI API and speak response."""
    if not AI_API_KEY:
        speak("AI feature is disabled because no API key is configured.")
        return

    headers = {
        "Authorization": f"Bearer {AI_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-oss-120b:fastest",
        "messages": [
            {"role": "system", "content": "Reply briefly, clearly, and helpfully."},
            {"role": "user", "content": command}
        ],
        "max_tokens": 200,
        "temperature": 0.3,
        "stream": False
    }

    try:
        response = requests.post(AI_URL, headers=headers, json=payload, timeout=20)

        if response.status_code == 200:
            result = response.json()
            answer = result["choices"][0]["message"]["content"].strip()

            with open("allcommandanswer.txt", "a", encoding="utf-8") as file:
                file.write(f"User: {command}\nNexa: {answer}\n\n")

            speak(answer)

        elif response.status_code == 401:
            speak("Invalid API key.")
        elif response.status_code == 403:
            speak("This API key does not have permission.")
        elif response.status_code == 429:
            speak("Too many requests. Please try again later.")
        else:
            speak("There was a problem getting the AI response.")

    except requests.exceptions.Timeout:
        speak("The request took too long.")
    except requests.exceptions.ConnectionError:
        speak("Please check your internet connection.")
    except Exception as e:
        print(f"AI error: {e}")
        speak("Something went wrong while processing your request.")


# ----------------------------
# Command Handling
# ----------------------------
def process_command(command: str) -> None:
    """Handle user command."""
    command = command.lower().strip()
    print(f"User said: {command}")

    for site_name, url in WEBSITES.items():
        if f"open {site_name}" in command:
            speak(f"Opening {site_name}")
            webbrowser.open(url)
            return

    speak("Let me think about that.")
    ai_process(command)


# ----------------------------
# Speech Input
# ----------------------------
def listen(timeout: int = 5, phrase_time_limit: int = 4) -> str | None:
    """Listen from microphone and return recognized text."""
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(
            source,
            timeout=timeout,
            phrase_time_limit=phrase_time_limit
        )

    try:
        text = recognizer.recognize_google(audio)
        print(f"Heard: {text}")
        return text.lower().strip()
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return None
    except Exception as e:
        print(f"Recognition error: {e}")
        return None


# ----------------------------
# Main App
# ----------------------------
def main() -> None:
    speak("Initializing Nexa AI")

    while True:
        try:
            word = listen(timeout=3, phrase_time_limit=2)

            if word == WAKE_WORD:
                speak("Yes, I am listening.")
                command = listen(timeout=5, phrase_time_limit=4)

                if command:
                    process_command(command)
                else:
                    speak("I did not catch your command.")

        except KeyboardInterrupt:
            speak("Goodbye")
            break
        except Exception as e:
            print(f"Main loop error: {e}")


if __name__ == "__main__":
    main()