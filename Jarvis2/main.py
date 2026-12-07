import webbrowser
import speech_recognition as sr
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI

newsapi="60160ad7728340f29509178582186ae6"

def aiprocess(command): 
    client = OpenAI( base_url="https://openrouter.ai/api/v1", api_key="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" ) 
    response = client.chat.completions.create( model="nvidia/nemotron-3-ultra-550b-a55b:free", 
                                              messages=[ {"role": "user", "content": command} ],
                                                extra_body={"reasoning": {"enabled": True}} )
    return response.choices[0].message.content

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link=musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r=requests.get("https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey=60160ad7728340f29509178582186ae6")
        data = r.json() 
        if data["status"] == "ok":
            for article in data["articles"]: 
                speak(article["title"])
        else: print("Error:", data.get("message"))

    else:
        #let openAI it
        output=aiprocess(c)
        speak(output)
        
    
def speak(text):
    # create a fresh engine each time so it keeps working in the loop
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

if __name__ == "__main__":
    speak("Initializing Jarvis...")

    #listen for wake word jarvis
    while True:
        r = sr.Recognizer()

        print("Recognizing")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=3, phrase_time_limit=3)
            word = r.recognize_google(audio)
            print("Heard:", word)

            if "jarvis" in word.lower():
                speak("Ya")
                #listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=8)
                command = r.recognize_google(audio)

                processCommand(command)

        except sr.WaitTimeoutError:
            pass
        except sr.UnknownValueError:
            pass
        except Exception as e:
            print("ERROR: {}".format(e))