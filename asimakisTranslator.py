import tempfile
import os
import pygame
from tkinter import *
from tkinter import messagebox
from gtts import gTTS
from deep_translator import GoogleTranslator
import time


# --- Δημιουργία παραθύρου ---
root = Tk()
root.title("Asimakis Translator & Speaker")
root.geometry("900x600")

# Κεντράρισμα παραθύρου
root.update_idletasks()
w = 900
h = 600
ws = root.winfo_screenwidth()
hs = root.winfo_screenheight()
x = (ws // 2) - (w // 2)
y = (hs // 2) - (h // 2)
root.geometry(f'{w}x{h}+{x}+{y}')

# --- Εικονίδιο ---
try:
    icon = PhotoImage(file="learnToListen.png")
    root.iconphoto(False, icon)
except Exception as e:
    print("Warning: could not load icon:", e)

# --- Ετικέτες και Περιοχές Κειμένου ---
Label(root, text="Enter English text:", font=("Segoe UI", 12, "bold")).pack(pady=10)
input_text = Text(root, height=8, width=80, wrap=WORD, font=("Segoe UI", 11))
input_text.pack(pady=5)
input_text.bind("<Return>", lambda event: convert_and_translate())


save_audio_var = BooleanVar()
translate_audio_var = BooleanVar()
translate_audio_var.set(True)

chk_save = Checkbutton(root, text="Save English audio", variable=save_audio_var)
chk_save.pack()
chk_greek = Checkbutton(root, text="Also generate Greek audio", variable=translate_audio_var)
chk_greek.pack()

Label(root, text="Greek Translation:", font=("Segoe UI", 12, "bold")).pack(pady=10)
output_text = Text(root, height=8, width=80, wrap=WORD, font=("Segoe UI", 11), bg="#f2f2f2")
output_text.pack(pady=5)



def play_audio(file_path):
    """Αναπαραγωγή ήχου με pygame"""
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        root.update()
        time.sleep(0.1)


def convert_and_translate():
    text = input_text.get("1.0", END).strip()
    if not text:
        messagebox.showwarning("Empty Input", "Please enter some English text first.")
        return

    try:
        # --- Μετάφραση με deep-translator ---
        translation = GoogleTranslator(source='en', target='el').translate(text)
    except Exception as e:
        messagebox.showerror("Translation Error", f"An error occurred during translation:\n{e}")
        return

    # --- Εμφάνιση Μετάφρασης ---
    output_text.delete("1.0", END)
    output_text.insert(END, translation)

    try:
        # --- Αγγλικό ηχητικό ---
        tts_en = gTTS(text=text, lang='en')
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
            temp_en = fp.name
        tts_en.save(temp_en)

        if save_audio_var.get():
            tts_en.save("english_audio.mp3")

        # --- Αναπαραγωγή Αγγλικού ήχου ---
        play_audio(temp_en)

        # --- Ελληνικό ηχητικό (αν ζητηθεί) ---
        if translate_audio_var.get():
            tts_gr = gTTS(text=translation, lang='el')
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp2:
                temp_gr = fp2.name
            tts_gr.save(temp_gr)
            tts_gr.save("greek_audio.mp3")
            play_audio(temp_gr)


            #os.remove(temp_gr)
    except Exception as e:
        messagebox.showerror("Audio Error", f"An error occurred while generating or playing audio:\n{e}")


Button(root, text="Translate & Speak", font=("Segoe UI", 12, "bold"),
       command=convert_and_translate).pack(pady=20)

root.mainloop()
