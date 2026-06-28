import pyttsx3
def speak(text):
    engine=pyttsx3.init('sapi5')
    engine.setProperty('rate',150)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
if __name__=="__main__":
    print("HY I AM YOUR PERSONAL SPEAKING ASSISTANT")
    while True:
        x=input("what you want me to speak:  ")
        if x=="q":
            break
        speak(x)