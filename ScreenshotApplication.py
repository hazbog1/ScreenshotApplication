import os
import time
import tkinter as tk
from tkinter import filedialog
from pynput import mouse
import mss

# -------------------------
# Select Screenshot Folder
# -------------------------
def select_folder():
    root = tk.Tk()
    root.withdraw()
    folder = filedialog.askdirectory()
    return folder.replace("\\", "/")

SAVE_DIR = select_folder()

print("✔️ Screenshots will be saved to:\n" + SAVE_DIR)
print("\n➡️ Press MIDDLE MOUSE BUTTON to take a screenshot.")

# -------------------------
# Take Screenshot with mss
# -------------------------
def take_screenshot():
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"screenshot_{timestamp}.png"
    filepath = os.path.join(SAVE_DIR, filename)

    with mss.mss() as sct:
        sct.shot(output=filepath)

    print(f"📸 Saved: {filepath}")

# -------------------------
# Mouse Listener
# -------------------------
def on_click(x, y, button, pressed):
    if button == mouse.Button.middle and pressed:
        take_screenshot()

def main():
    with mouse.Listener(on_click=on_click) as listener:
        listener.join()

if __name__ == "__main__":
    main()
