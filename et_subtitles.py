import mss  # Fast screenshot
import easyocr  # OCR
import tkinter as tk
from tkinter import ttk
import threading
import time
import numpy as np  # For image array
from transformers import pipeline  # For text translation


# Load ET-to-EN translator (best open model for this pair)
translator = pipeline("translation", model="Helsinki-NLP/opus-mt-tc-big-et-en")

# OCR reader (Estonian support)
reader = easyocr.Reader(['et'], gpu=False)  # Set gpu=True if NVIDIA available for speedup

# GUI setup
root = tk.Tk()
root.title("Estonian to English Subtitles")
root.attributes('-topmost', True)  # Always on top
root.attributes('-alpha', 0.8)     # Semi-transparent
root.geometry("600x200")           # Window size; adjust as needed
subtitle_text = tk.StringVar()
label = ttk.Label(root, textvariable=subtitle_text, font=("Arial", 14), wraplength=580, justify="center")
label.pack(expand=True)

# Global for last text (to avoid re-translating unchanged subs)
last_et_text = ""

def process_subtitles():
    global last_et_text
    sct = mss.mss()  # Initialize inside thread to fix thread-local issue
    while True:
        # Capture screen region (REPLACE with your values from find_region.py)
        monitor = {"top": 1098, "left": 845, "width": 827, "height": 306}  # Example: Bottom subtitle bar
        img = sct.grab(monitor)
        img_np = np.array(img)  # Convert to numpy array for OCR
        
        # OCR to Estonian text
        result = reader.readtext(img_np, detail=0)  # detail=0 for text only
        et_text = ' '.join(result).strip()  # Join lines, clean
        
        if et_text and et_text != last_et_text:  # Only translate if changed
            last_et_text = et_text
            # Translate to English
            en_text = translator(et_text)[0]["translation_text"]
            subtitle_text.set(en_text)
        elif not et_text:
            print("Debug: No text detected in this capture.")  # Optional debug
        
        time.sleep(0.5)  # Check every 0.5s; adjust for responsiveness vs CPU

# Run OCR loop in background thread (no args needed now)
threading.Thread(target=process_subtitles, daemon=True).start()

root.mainloop()