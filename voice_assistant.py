import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import requests
import smtplib
from email.message import EmailMessage

# ========== SPEECH ENGINE FIX ==========
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 175)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# ========== LISTEN ==========
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        speak("I could not understand. Please say that again.")
        return ""
    except sr.RequestError:
        speak("Network error.")
        return ""

# ========== TIME & DATE ==========
def get_time():
    return datetime.datetime.now().strftime("%I:%M %p")

def get_date():
    return datetime.date.today().strftime("%B %d, %Y")

# ========== WEATHER ==========
def get_weather(city):
    api_key = "YOUR_OPENWEATHER_API_KEY"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    data = requests.get(url).json()

    if data.get("cod") != 200:
        return "City not found."

    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]
    return f"The temperature in {city} is {temp} degrees with {desc}"

# ========== EMAIL ==========
def send_email(to, subject, content):
    email = EmailMessage()
    email["From"] = "YOUR_EMAIL@gmail.com"
    email["To"] = to
    email["Subject"] = subject
    email.set_content(content)

    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login("YOUR_EMAIL@gmail.com", "YOUR_APP_PASSWORD")
    server.send_message(email)
    server.quit()

# ========== MAIN ASSISTANT ==========
def assistant():
    speak("Hello Dharshana. I am ready to help you.")

    while True:
        command = listen()

        if "hello" in command:
            speak("Hello! Nice to meet you.")

        elif "time" in command:
            speak("The current time is " + get_time())

        elif "date" in command:
            speak("Today's date is " + get_date())

        elif "search" in command:
            speak("What should I search for?")
            query = listen()
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak("Here are the results.")

        elif "weather" in command:
            speak("Which city?")
            city = listen()
            speak(get_weather(city))

        elif "wikipedia" in command:
            speak("What topic?")
            topic = listen()
            try:
                result = wikipedia.summary(topic, sentences=2)
                speak(result)
            except:
                speak("Sorry, I couldn't find that.")

        elif "email" in command:
            speak("Enter receiver email.")
            to = input("Enter Email: ")
            speak("What is the subject?")
            subject = listen()
            speak("What is the message?")
            content = listen()
            send_email(to, subject, content)
            speak("Email sent successfully.")

        elif "remind me" in command:
            speak("What should I remind you?")
            reminder = listen()
            speak("Reminder saved: " + reminder)

        elif "exit" in command:
            speak("Goodbye Dharshana.")
            break

        else:
            speak("Command not recognized.")

# ========== RUN ==========
assistant()
