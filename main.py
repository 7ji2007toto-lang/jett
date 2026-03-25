import os
import tkinter as tk
import customtkinter as ctk
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame
from PIL import Image, ImageTk

# ─── State ────────────────────────────────────────────────────────────────────
n = 0          # current song index
is_paused = False
song_length = 0

# ─── Paths ────────────────────────────────────────────────────────────────────
path           = "/home/taha/Music/"
path_to_photos = "/home/taha/Pictures/pfps/"

# ─── App setup ────────────────────────────────────────────────────────────────
ctk.set_default_color_theme("green")
ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.title("音楽プレーヤー🎵")
app.geometry("600x500")

# ─── Load files ───────────────────────────────────────────────────────────────
mp3s   = [f"/{path}/{file}" for file in os.listdir(path)        if file.endswith(".mp3")]
names  = [file              for file in os.listdir(path)        if file.endswith(".mp3")]
covers = [f"{path_to_photos}/{pic}" for pic in os.listdir(path_to_photos)]
name   = names[n]

# ─── Widgets ──────────────────────────────────────────────────────────────────
progress_bar = ctk.CTkProgressBar(master=app, progress_color="#195d26")
progress_bar.place(relx=0.5, rely=0.65, anchor=tk.CENTER)


# ─── Functions ────────────────────────────────────────────────────────────────

def get_album_cover(song_name, n):
    """Load and display the cover image and song name label for index n."""
    image1 = Image.open(covers[n])
    image2 = image1.resize((250, 250))
    load   = ImageTk.PhotoImage(image2)

    label1 = tk.Label(app, image=load)
    label1.image = load  # keep a reference so GC doesn't kill it
    label1.place(relx=0.5, rely=0.47, anchor=tk.CENTER)

    song_name_label = tk.Label(text=song_name, bg='#222222', fg='white')
    song_name_label.place(relx=.35, rely=.6)


def play_music():
    """Load and play the current song, update cover and kick off progress loop."""
    global song_length

    song        = pygame.mixer.Sound(mp3s[n])
    song_length = song.get_length() * 3  # * 3 to give the progress bar more range
    song_name   = mp3s[n]
    name        = names[n]

    pygame.mixer.music.load(song_name)
    pygame.mixer.music.play()
    pygame.mixer.music.set_volume(.5)

    get_album_cover(name, n)
    update_progress()


def skip_function():
    """Advance to the next song, wrapping around to 0 at the end."""
    global n
    n = 0 if n == len(mp3s) - 1 else n + 1
    pygame.mixer.music.unload()
    play_music()


def get_back():
    """Go back one song, wrapping around to the last song at the start."""
    global n
    n = len(mp3s) - 1 if n == 0 else n - 1
    pygame.mixer.music.unload()
    play_music()


def update_progress():
    """Poll playback position every 300ms and update the progress bar.
    Auto-skips to next song when playback ends (but not when paused)."""
    global is_paused
    if pygame.mixer.music.get_busy():
        pos = pygame.mixer.music.get_pos() / 1000  # ms → seconds
        progress_bar.set(pos / song_length)        # normalize to 0–1
    elif not is_paused:
        skip_function()  # song finished naturally, advance
    app.after(300, update_progress)  # schedule next poll on main thread


def pause():
    """Pause playback and flag is_paused so update_progress doesn't auto-skip."""
    global is_paused
    pygame.mixer.music.pause()
    is_paused = True


def unpause():
    """Resume playback and clear the paused flag."""
    global is_paused
    pygame.mixer.music.unpause()
    is_paused = False


def volume(value):
    """Set playback volume. Called by the slider (value is 0.0–1.0)."""
    pygame.mixer.music.set_volume(value)


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    pygame.mixer.init()

    play_button = ctk.CTkButton(master=app, text="play",   command=play_music,    height=10)
    play_button.place(relx=0.5,  rely=0.7, anchor=tk.CENTER)

    skip        = ctk.CTkButton(master=app, text="⏭",     command=skip_function, width=6, height=8)
    skip.place(relx=0.6,  rely=0.7, anchor=tk.CENTER)

    back        = ctk.CTkButton(master=app, text="⏮",     command=get_back,      width=6, height=8)
    back.place(relx=0.4,  rely=0.7, anchor=tk.CENTER)

    slider      = ctk.CTkSlider(master=app, from_=0, to=1, command=volume)
    slider.place(relx=0.5, rely=0.74, anchor=tk.CENTER)

    pause_button   = ctk.CTkButton(master=app, text="⏸",  command=pause,         width=6, height=8)
    pause_button.place(relx=0.36, rely=0.7, anchor=tk.CENTER)

    unpause_button = ctk.CTkButton(master=app, text="▶",  command=unpause,       width=6, height=8)
    unpause_button.place(relx=0.64, rely=0.7, anchor=tk.CENTER)

    app.mainloop()


if __name__ == "__main__":
    main()
