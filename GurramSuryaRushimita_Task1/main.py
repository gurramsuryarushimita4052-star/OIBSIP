import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import urllib.parse
import random

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)


# Function to speak
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# Function to get current date and time
def get_date_time():
    now = datetime.datetime.now()

    current_date = now.strftime("%d %B %Y")
    current_time = now.strftime("%I:%M %p")

    speak(f"Today's date is {current_date} and the time is {current_time}.")


# Function to handle voice commands
def process_command(query):

    query = query.lower().strip()

    # Exit assistant
    if any(word in query for word in ["stop", "exit", "goodbye"]):
        speak("Goodbye! It was nice talking to you.")
        return False

    # Date and time together
    elif "date and time" in query or "time and date" in query:
        get_date_time()

    # Open Google
    elif "google" in query and "open" in query:
        speak("Opening Google.")
        webbrowser.open("https://www.google.com")

    # Open YouTube
    elif "youtube" in query and "open" in query:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")

    # Search Google
    elif "search" in query:
        search_query = query.replace("search", "", 1).strip()

        if search_query:
            speak("Searching Google for " + search_query)
            encoded_query = urllib.parse.quote_plus(search_query)
            webbrowser.open(
                "https://www.google.com/search?q=" + encoded_query
            )
        else:
            speak("Please tell me what you want to search.")

    # Date only
    elif "date" in query:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + current_date)

    # Time only
    elif "time" in query:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The current time is " + current_time)

    # Laughter and jokes
    elif any(word in query for word in [
        "haha", "hahaha", "laugh", "funny", "joke", "lol"
    ]):
        responses = [
            "Haha! You seem to be having fun!",
            "Your laughter makes this conversation cheerful!",
            "That's funny! Keep smiling!"
        ]
        speak(random.choice(responses))

    # Scolding and anger
    elif any(word in query for word in [
        "angry", "irritating", "annoying", "wrong",
        "useless", "stupid", "bad assistant"
    ]):
        responses = [
            "I'm sorry. I'll try to do better.",
            "I understand you're frustrated. Let me correct my mistake.",
            "Sorry about that. Please tell me how I can improve."
        ]
        speak(random.choice(responses))

    # Appreciation
    elif any(word in query for word in [
        "excellent", "amazing", "awesome", "well done",
        "good job", "great work", "you are great"
    ]):
        responses = [
            "Thank you so much! I'm happy to help.",
            "That means a lot! Let's keep going.",
            "Thank you! I'll continue doing my best."
        ]
        speak(random.choice(responses))

    # Sadness
    elif any(word in query for word in [
        "sad", "unhappy", "upset", "feeling bad"
    ]):
        speak("I'm sorry you're feeling this way. I'm here to listen if you want to talk.")

    # Happiness
    elif any(word in query for word in [
        "happy", "excited", "wonderful", "feeling good"
    ]):
        speak("That's wonderful! I'm happy to hear that.")

    # Greetings
    elif any(word in query for word in [
        "hello", "hi", "hey", "good morning",
        "good afternoon", "good evening"
    ]):
        speak("Hello! It's lovely to talk to you. How can I help?")

    # Introduction
    elif "who are you" in query:
        speak("I am your Python voice assistant. I can listen, respond, and perform useful tasks.")

    # Assistant abilities
    elif "what can you do" in query:
        speak("I can open websites, search Google, tell you the date and time, and respond to different conversational phrases.")

    # Help
    elif "help me" in query or "can you help" in query:
        speak("Of course! Tell me what you need help with.")

    # Artificial Intelligence
    elif "what is ai" in query or "artificial intelligence" in query:
        speak("Artificial Intelligence is technology that enables machines to perform tasks that normally require human intelligence.")

    # Higher studies
    elif "higher studies" in query or "masters" in query:
        speak("After your B Tech, you can consider M Tech, MS abroad, MBA, or research programs. Your choice depends on your interests and career goals.")

    # Python
    elif "python" in query:
        speak("Python is a popular programming language used in artificial intelligence, machine learning, automation, and web development.")

    # Thanks
    elif "thank you" in query or "thanks" in query:
        speak("You're welcome! Always happy to help.")

    # Unknown command
    else:
        speak("I am still learning. Could you please say that in another way?")


    return True


# Function to listen continuously
def listen():

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone(
            device_index=1,
            sample_rate=44100,
            chunk_size=1024
        ) as source:

            print("Adjusting microphone...")
            recognizer.adjust_for_ambient_noise(source, duration=2)

            recognizer.energy_threshold = 300
            recognizer.dynamic_energy_threshold = True
            recognizer.pause_threshold = 0.8

            speak("Hello! I am your voice assistant.")
            speak("How can I help you today?")

            while True:

                try:
                    print("\nListening...")

                    audio = recognizer.listen(
                        source,
                        timeout=20,
                        phrase_time_limit=10
                    )

                    # Convert speech into text
                    query = recognizer.recognize_google(audio)

                    print("You said:", query)

                    # Process voice command
                    if not process_command(query):
                        break

                except sr.UnknownValueError:
                    speak("Sorry, I could not understand. Please try again.")

                except sr.RequestError:
                    speak("Internet connection problem. Please check your internet.")
                    break

                except sr.WaitTimeoutError:
                    print("No speech detected. Listening again.")

    except Exception as e:
        print("Error:", e)
        speak("Something went wrong.")


# Start assistant
if __name__ == "__main__":
    listen()