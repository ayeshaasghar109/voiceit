from gtts import gTTS
import pygame
import time
import threading
import database
import os
from deep_translator import GoogleTranslator
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "output.mp3")

languages={
                "1":("English","en"),
                "2":("Urdu","ur"),
                "3":("French","fr"),
                "4":("Italian","it"),
                "5":  ("Arabic",     "ar"),
                "6":  ("Hindi",      "hi"),
                "7":  ("Spanish",    "es"),
                "8":  ("German",     "de"),
                "9":  ("Chinese",    "zh"),
                "10": ("Japanese",   "ja"),
                "11": ("Korean",     "ko"),
                "12": ("Russian",    "ru"),
                "13": ("Turkish",    "tr"),
                "14": ("Portuguese", "pt"),
                "15": ("Persian",    "fa")
}
def translate(text, lang_code):
    if lang_code == 'en':
        return text
    
    # check cache first
    cached = database.get_cached_translation(text, lang_code)
    if cached:
        print("Cache hit!")  # remove this later
        return cached
    
    # not in cache — call API
    from deep_translator import GoogleTranslator
    translated = GoogleTranslator(source='en', target=lang_code).translate(text)
    
    # save to cache for next time
    database.save_to_cache(text, lang_code, translated)
    
    return translated

def speak_async(text, lang_code):
    translated_text = translate(text, lang_code)
    pygame.mixer.init()
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
    tts = gTTS(translated_text, lang=lang_code)
    tts.save(OUTPUT_FILE)          # full path
    pygame.mixer.music.load(OUTPUT_FILE)  # full path
    pygame.mixer.music.play()
    time.sleep(3)
def speak(text, lang_code):
    thread = threading.Thread(target=speak_async, args=(text, lang_code))
    thread.start()