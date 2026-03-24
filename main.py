import os
import tkinter as tk
import customtkinter as ctk
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame
from PIL import Image, ImageTk
import threading
import time
import math

def main():
    ctk.set_default_color_theme("green")
    ctk.set_appearance_mode("dark")
    app = ctk.CTk()
    app.title("音楽プレーヤー🎵")
    app.geometry("600x500")
    app.mainloop()

if __name__ == "__main__":
    main()
