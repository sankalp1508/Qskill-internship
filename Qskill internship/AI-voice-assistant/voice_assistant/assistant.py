import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import time

# ---------------- INIT ----------------
engine = pyttsx3.init()
recognizer = sr.Recognizer()

can_listen = 1   # 1 = allow listen, 0 = speaking


# ---------------- SPEAK (BLOCKING) ----------------
def speak(text):
    global can_listen
    can_listen = 0   
    engine.stop()# block mic
    engine.say(text)
    engine.runAndWait()    
    time.sleep(0.6)# BLOCKING
    can_listen = 1              # allow mic


# ---------------- LISTEN ----------------
def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source,duration=0.3)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""


# ---------------- WISH FUNCTION ----------------
def wish():
    hour = datetime.datetime.now().hour
    if hour < 12:
        return("Good Morning sankalp.......")
    elif hour < 18:
        return("Good Afternoon sankalp.........")
    else:
        return("Good Evening sankalp......")

# ---------------- MAIN PROGRAM ----------------
if __name__ == "__main__":

    greeting= wish()
    speak(f"{greeting} hey whass up! I am your assistant. How can I help you today?,,,, wanna know the time, open google or search something on the web?")
   

    while True:
        if can_listen == 1:
            command = listen()

            if "time" in command:
                time_now = datetime.datetime.now().strftime("%I:%M %p")
                print(f"The time is {time_now}")
           
                speak(f"The time is {time_now}")
            

            elif "open google" in command:
                speak("Opening Google")
                time.sleep(0.7)
                webbrowser.open("https://www.google.com")
                continue
                

            elif "search" in command:
                speak("What should I search?")
                query = listen()
                if query != "":
                    speak(f"Searching for {query}")
                    time.sleep(0.7)
                    webbrowser.open(f"https://www.google.com/search?q={query}")
                    continue

            elif "exit" in command or "stop" in command:
                speak("Goodbye")
                break

        time.sleep(0.1)
