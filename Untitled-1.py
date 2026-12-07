
import tkinter as tk
from tkinter import messagebox, ttk
from deep_translator import MyMemoryTranslator
import pyttsx3

# Initialize speech engine
engine = pyttsx3.init()

# Supported language codes
language_options = {
    "Telugu": "te-IN",
    "Hindi": "hi-IN",
    "English": "en-GB",
    "German": "de-DE",
    "Spanish": "es-ES",
    "Tamil": "ta-IN",
    "French": "fr-FR",
    "Kannada": "kn-IN",
    "Malayalam": "ml-IN",
    "Japanese": "ja-JP",
    "Chinese": "zh-CN",
    "Arabic": "ar-SA"
}

# Translation function
def translate_text(text, dest_language):

    translator = MyMemoryTranslator(
        source="en-GB",
        target=dest_language
    )

    return translator.translate(text)


# Translate button
def start():

    english_text = text_entry.get().strip()
    selected_language = language_var.get()

    if not english_text:
        messagebox.showerror(
            "Error",
            "Please enter English text."
        )
        return

    if selected_language not in language_options:
        messagebox.showerror(
            "Error",
            "Please select a language."
        )
        return

    translate_button.config(state="disabled")
    app.update_idletasks()

    try:

        language_code = language_options[selected_language]

        # Translate English text
        translated_text = translate_text(
            english_text,
            language_code
        )

        if not translated_text:
            messagebox.showerror(
                "Error",
                "Translation failed. Try again."
            )
            return

        # Display translated text
        result_label.config(
            text=f"{selected_language}:\n{translated_text}"
        )

        # Speak translated text
        try:
            engine.say(translated_text)
            engine.runAndWait()

        except Exception as speech_error:
            messagebox.showwarning(
                "Speech Error",
                "Translation successful, but speech is unavailable.\n"
                + str(speech_error)
            )

    except Exception as e:

        messagebox.showerror(
            "Translation Error",
            str(e)
        )

    finally:
        translate_button.config(state="normal")


# Restart button
def restart():

    text_entry.delete(0, tk.END)
    result_label.config(text="")
    language_var.set("Telugu")


# GUI window
app = tk.Tk()

app.title("Multi Language Translator")
app.geometry("600x650")
app.resizable(False, False)

# Heading
tk.Label(
    app,
    text="MULTI LANGUAGE TRANSLATOR",
    font=("Arial", 20, "bold"),
    fg="blue"
).pack(pady=25)

# Input label
tk.Label(
    app,
    text="Enter English Text:",
    font=("Arial", 12, "bold")
).pack()

# Input box
text_entry = tk.Entry(
    app,
    width=50,
    font=("Arial", 12)
)

text_entry.pack(pady=15)

# Language label
tk.Label(
    app,
    text="Select Target Language:",
    font=("Arial", 12, "bold")
).pack(pady=10)

# Dropdown
language_var = tk.StringVar(value="Telugu")

language_dropdown = ttk.Combobox(
    app,
    textvariable=language_var,
    values=list(language_options.keys()),
    state="readonly",
    font=("Arial", 11),
    width=25
)

language_dropdown.pack(pady=10)

# Translate button
translate_button = tk.Button(
    app,
    text="Translate and Speak",
    command=start,
    bg="lightblue",
    font=("Arial", 12, "bold"),
    width=22
)

translate_button.pack(pady=20)

# Restart button
restart_button = tk.Button(
    app,
    text="Restart",
    command=restart,
    font=("Arial", 11),
    width=15
)

restart_button.pack()

# Result heading
tk.Label(
    app,
    text="Translated Text:",
    font=("Arial", 12, "bold")
).pack(pady=15)

# Result display
result_label = tk.Label(
    app,
    text="",
    font=("Arial", 14),
    fg="green",
    wraplength=520,
    justify="center"
)

result_label.pack(pady=15)

# Run application
app.mainloop()
