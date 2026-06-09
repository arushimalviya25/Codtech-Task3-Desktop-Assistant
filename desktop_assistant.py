import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize the text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    """Makes the assistant speak out loud."""
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen_command():
    """Listens for audio input from the microphone and converts it to text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.pause_threshold = 1
        # Adjust for background noise
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            print("Recognizing...")
            query = recognizer.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")
            return query.lower()
        except sr.UnknownValueError:
            print("Sorry, I didn't catch that. Could you repeat?")
            return "none"
        except sr.RequestError:
            print("Network error. Checking alternative processing...")
            return "none"
        except Exception as e:
            return "none"

def run_assistant():
    speak("Hello! I am your Desktop Assistant. How can I help you today?")
    
    while True:
        query = listen_command()
        
        if 'none' in query:
            continue
            
        # Command 1: Tell the current time
        if 'time' in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}")
            
        # Command 2: Open Google
        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")
            
        # Command 3: Open YouTube
        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")
            
        # Command 4: Exit the assistant
        elif 'exit' in query or 'stop' in query:
            speak("Goodbye! Have a wonderful day.")
            break

if __name__ == "__main__":
    run_assistant()
