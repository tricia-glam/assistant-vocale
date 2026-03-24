import customtkinter as ctk
import speech_recognition as sr
from youtube_search import YoutubeSearch
import pyttsx3
import webbrowser

# Configuration de l'app
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Assistant Vocal")
app.geometry("500x400")

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def recognize_speech():
    # Suppression de sr.MicrophoneError qui n'existe pas
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("Parlez maintenant...")
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)
            
            try:
                command = recognizer.recognize_google(audio, language="fr-FR")
                print(f"Vous avez dit : {command}")
                return command.lower()
            except sr.UnknownValueError:
                print("Voix non reconnue")
                speak("Je n'ai pas compris")
                return ""
            except sr.RequestError:
                speak("Erreur de connexion réseau")
                return ""
    except Exception as e:
        # C'est ici que l'erreur PyAudio sera attrapée si non installé
        print(f"Erreur système (Vérifiez PyAudio) : {e}")
        speak("Le microphone ne répond pas")
        return ""

def execute_command():
    print("\n=== Écoute en cours ===")
    command = recognize_speech()
    
    if not command:
        return 
    
    # Correction de la logique de détection
    if "ouvre" in command and "youtube" in command:
        speak("Ouverture de Youtube")
        webbrowser.open("https://www.youtube.com/")
        
    elif "joue" in command or "recherche" in command:
        song_name = command.replace("joue", "").replace("recherche", "").strip()
        if not song_name:
            speak("Que voulez-vous écouter ?")
            return
        
        speak(f"Recherche de {song_name} sur Youtube") 
        try:
            results = YoutubeSearch(song_name, max_results=1).to_dict()
            if results:
                video_url = f"https://www.youtube.com/watch?v={results[0]['id']}"
                speak(f"Lecture de {results[0]['title']}")
                webbrowser.open(video_url)
        except Exception as e:
            print(f"Erreur YouTube : {e}")
            speak("Erreur lors de la recherche")

    elif "quitter" in command or "ferme" in command:
        speak("Au revoir")
        app.destroy()

# Interface
label = ctk.CTkLabel(app, text="Cliquer sur le bouton pour écouter", font=("Helvetica", 16))
label.pack(pady=30)

ecoute_bouton = ctk.CTkButton(app, text="ÉCOUTER", command=execute_command, height=40, width=200)
ecoute_bouton.pack(pady=10)

quitter_bouton = ctk.CTkButton(app, text="Quitter", command=app.quit, fg_color="red", width=200)
quitter_bouton.pack(pady=10)

app.mainloop()