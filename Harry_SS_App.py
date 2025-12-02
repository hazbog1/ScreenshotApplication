import tkinter as tk
from tkinter import filedialog
import mss
from pynput import mouse
import time
import os
import threading
import ctypes

flavour = "0.1"
Courier1 = ("Courier", 10, "bold")
flash_on = False
flash_id = None
selected_directory = None
listener_thread = None
mouse_listener = None

waffle = tk.Tk()
waffle.title("Screenshot Application")
waffle.geometry("400x400")
waffle.resizable(False, False)

for i in range(0, 1):
    waffle.columnconfigure(i, weight=1)

for i in range(1, 10):
    waffle.rowconfigure(i, weight=1)

waffle.grid_rowconfigure(11, weight=1)

cherry_title = tk.Label(waffle, text="Screenshot Application", font=Courier1)
cherry_title.grid(column=0, row=0, columnspan=2, sticky="n")

def cherry_cherry():
    cherry_drip_about = tk.Toplevel(waffle)
    cherry_drip_about.title("About")
    cherry_drip_about.geometry("250x200")
    cherry_drip_about.resizable(False, False)
    cherry_drip_about_label = tk.Label(cherry_drip_about, text=f"Current Version:\n{flavour}")
    cherry_drip_about_label.pack(side="top", pady=20)

    cherry_fall_off = tk.Button(cherry_drip_about, text="Close", width=20, bg="light coral",
                                command=lambda:cherry_drip_about.destroy())
    cherry_fall_off.pack(side="bottom", pady=40)

def flake_flake():
    flake_help = tk.Toplevel(waffle)
    flake_help.title("Help")
    flake_help.geometry("250x350")
    flake_help.resizable(False, False)

    flake_title = tk.Label(flake_help, text="Help!")
    flake_title.pack(side="top")

    chocolate_flake_drizzle = """
So, you wanna hear a story, eh?
Well, have I got the story for you!

To use this application, firstly, select a directory for the screenshots to be saved to.
Next, click the 'Start!' button.
While the application says 'Running', every time you press the middle mouse button, 
a screenshot will be taken and saved to the selected directory.

To stop the application from controlling the middle mouse button, press 'Stop', or,
close the application.

Enjoy!"""

    flake_help_text = tk.Label(flake_help, text=chocolate_flake_drizzle, wraplength=230)
    flake_help_text.pack(side="top")
    flake_help_fall_off = tk.Button(flake_help, text="Close", width=20, bg="light coral",
                                    command=lambda:flake_help.destroy())
    flake_help_fall_off.pack(side="top", pady=5)

def start_licking():
    global flash_on, flash_id, listener_thread, mouse_listener
    if not selected_directory:
        insert_filling("Please select a directory first!")
        return

    green_sprinkle.config(state="disabled")
    drip_status_colour.config(text="         ")
    insert_filling("Running...")

    flash_on = True

    def flash_label():
        global flash_on, flash_id
        if flash_on:
            drip_status_colour.config(bg="light green")
        else:
            drip_status_colour.config(bg="white")
        flash_on = not flash_on
        flash_id = waffle.after(500, flash_label)

    flash_label()

    def take_screenshot():
        if not selected_directory:
            insert_filling("No directory selected!")
            return
        timestamp = time.strftime("%d-%m-%Y %H-%M-%S", time.localtime())
        filename = f"screenshot_{timestamp}.png"
        filepath = os.path.join(selected_directory, filename)
        with mss.mss() as sct:
            sct.shot(output=filepath)
        insert_filling(f"Saved screenshot: {filename}")

    def run_listener():
        global mouse_listener

        def on_click(x, y, button, pressed):
            if button == mouse.Button.middle and pressed:
                take_screenshot()

        mouse_listener = mouse.Listener(on_click=on_click)
        mouse_listener.start()
        mouse_listener.join()  # Keep thread alive

    listener_thread = threading.Thread(target=run_listener, daemon=True)
    listener_thread.start()

def stop_licking():
    global flash_id, mouse_listener
    drip_status_colour.config(text="         ", fg="light coral")
    insert_filling("Stopped.\nDirectory cleared.\nSelect a new directory to continue.")
    green_sprinkle.config(state="disabled")

    if flash_id is not None:
        waffle.after_cancel(flash_id)
        flash_id = None
        drip_status_colour.config(bg="light coral")

    if mouse_listener is not None:
        mouse_listener.stop()
        mouse_listener = None

def select_flavour():
    global selected_directory
    flavour_selection = filedialog.askdirectory()
    if flavour_selection:
        selected_directory = flavour_selection
        bite_flavour_selection = flavour_selection.strip()[-20:]
        insert_filling(f"Directory: {bite_flavour_selection} selected!")
        green_sprinkle.config(state="normal")



drip_about = tk.Button(waffle, text="About", width=5, command=cherry_cherry)
drip_about.grid(column=1, row=0, sticky="n")

drip_help = tk.Button(waffle, text="Help", width=5, command=flake_flake)
drip_help.grid(column=1, row=1, sticky="n")

drip_status = tk.Label(waffle, text="Status")
drip_status.grid(column=1, row=11, sticky="s")
drip_status_colour = tk.Label(waffle, text="         ", bg="light coral", bd=2, relief="solid", pady=5)
drip_status_colour.grid(column=1, row=12, sticky="s")

vanilla_or_chocolate = tk.Label(waffle, text="Select Directory: ")
vanilla_or_chocolate.grid(column=0, row=1, sticky="w", padx=10)
vanilla_or_strawberry = tk.Button(waffle, text="Select", width=15, command=select_flavour)
vanilla_or_strawberry.grid(column=0, row=1, sticky="e", padx=100)


# Placeholder to avoid the flavour_has_been_selected label from pushing the buttons downwards the waffle
# window when a directory has been selected.

green_sprinkle = tk.Button(waffle, text="Start", width=5, bg="light green", command=start_licking)
green_sprinkle.grid(column=0, row=6, sticky="w", padx=90)
green_sprinkle.config(state="disabled")

red_sprinkle = tk.Button(waffle, text="Stop", width=5, bg="light coral", command=stop_licking)
red_sprinkle.grid(column=0, row=6, sticky="e", padx=50)


# Console!
waffle_cone = tk.Frame(waffle)
waffle_cone.grid(column=0, row=11, sticky="s", padx=10, pady=0)

waffle_cone_filling = tk.Text(waffle_cone, height=10, bg="white", fg="black")
waffle_cone_filling.pack(side="left", fill="both", expand=True)

waffle_cone_scrollbar = tk.Scrollbar(waffle_cone, command=waffle_cone_filling.yview)
waffle_cone_scrollbar.pack(side="right", fill="y")
waffle_cone_filling.config(yscrollcommand=waffle_cone_scrollbar.set)

def insert_filling(filling):
    waffle_cone_filling.insert(tk.END, filling + "\n")
    waffle_cone_filling.see(tk.END)

insert_filling("Please select a directory.")






waffle.mainloop()

