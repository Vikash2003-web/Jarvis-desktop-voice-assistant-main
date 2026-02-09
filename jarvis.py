import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import datetime
from openai import OpenAI

# ================= OPENAI CLIENT =================
client = OpenAI()   # API key env variable se auto load hogi

# ================= TEXT TO SPEECH =================
engine = pyttsx3.init()
engine.setProperty("rate", 175)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# ================= SPEECH TO TEXT =================
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        command = r.recognize_google(audio, language="en-in")
        print("You said:", command)
        return command.lower()
    except:
        return ""

# ================= AI BRAIN =================
def aiReply(question):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=question
    )
    return response.output_text

# ================= MAIN PROGRAM =================
if __name__ == "__main__":
    speak("Jarvis is online. Say Jarvis activate")

    # -------- WAKE WORD LOOP --------
    while True:
        command = takeCommand()
        if "jarvis activate" in command or "activate jarvis" in command:
            speak("Jarvis activated")
            break

    # -------- MAIN INFINITE LOOP --------
    while True:
        command = takeCommand()

        if command == "":
            continue

        # ---------- OPEN COMMANDS ----------
        if "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "open whatsapp" in command:
            speak("Opening WhatsApp")
            webbrowser.open("https://web.whatsapp.com")

        elif "open notepad" in command:
            speak("Opening Notepad")
            os.system("notepad")

        elif "open calculator" in command:
            speak("Opening Calculator")
            os.system("calc")

        # ---------- TIME & DATE ----------
        elif "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {now}")

        elif "date" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {today}")

        # ---------- CLOSE COMMANDS ----------
        elif "close notepad" in command:
            speak("Closing Notepad")
            os.system("taskkill /f /im notepad.exe")

        elif "close calculator" in command:
            speak("Closing Calculator")
            os.system("taskkill /f /im calculator.exe")

        elif "close chrome" in command or "close google" in command:
            speak("Closing Chrome")
            os.system("taskkill /f /im chrome.exe")

        # ---------- EXIT ----------
        elif "exit" in command or "stop jarvis" in command or "close jarvis" in command:
            speak("Goodbye. Have a nice day.")
            break

        # ---------- AI RESPONSE ----------
        else:
            speak("Let me think")
            answer = aiReply(command)
            print("AI:", answer)
            speak(answer)
