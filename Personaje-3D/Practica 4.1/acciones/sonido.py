import pygame
import os

pygame.init()
pygame.mixer.init()

paths = {
    0: os.path.join(os.path.dirname(__file__), "sounds/tada.mp3"),
    1: os.path.join(os.path.dirname(__file__), "sounds/hypno.mp3"),
    2: os.path.join(os.path.dirname(__file__), "sounds/scary.mp3"),
    3: os.path.join(os.path.dirname(__file__), "sounds/whistle.mp3"),
    4: os.path.join(os.path.dirname(__file__), "sounds/e_laugh.mp3"),
    5: os.path.join(os.path.dirname(__file__), "sounds/impact.mp3"),
    6: os.path.join(os.path.dirname(__file__), "sounds/song.mp3")
}

def play_sound(no_sound):
    audio_file = paths.get(no_sound)
    pygame.mixer.music.load(audio_file)
    pygame.mixer_music.play()

def stop_sound():
    pygame.mixer_music.stop()