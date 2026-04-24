import tkinter as tk
from googletrans import Translator

translator = Translator()

def translate_text():
    text = text_input.get("1.0", tk.END).strip()
    lang = lang_input.get().strip()

    if text == "" or lang == "":
        output_label.config(text="Enter text and language")
        return

    try:
        translated = translator.translate(text, dest=lang)
        output_label.config(text=translated.text)
    except:
        output_label.config(text="Error")

root = tk.Tk()
root.title("AI Translator")
root.geometry("400x400")

# Title
tk.Label(root, text="AI Language Translator", font=("Arial", 14)).pack(pady=10)

# Text input
tk.Label(root, text="Enter Text:").pack()
text_input = tk.Text(root, height=5)
text_input.pack()

# Language input
tk.Label(root, text="Enter Language Code (hi, te, fr, es):").pack()
lang_input = tk.Entry(root)
lang_input.pack()
lang_input.insert(0, "hi")

# Button
tk.Button(root, text="Translate", command=translate_text).pack(pady=10)

# Output
output_label = tk.Label(root, text="")
output_label.pack(pady=10)

root.mainloop()