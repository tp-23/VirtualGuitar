import pygame
import os

class SoundPlayer:
    def __init__(self):
        pygame.mixer.init()
        self.current = None
        self.sounds = {}

        base = os.path.dirname(__file__)
        sound_dir = os.path.join(base, "sounds")

        for chord in ["C", "D", "E", "G"]:
            path = os.path.join(sound_dir, f"{chord}.wav")
            if os.path.exists(path):
                self.sounds[chord] = pygame.mixer.Sound(path)

    def play(self, chord):
        if chord is None or chord == self.current:
            return

        if chord in self.sounds:
            self.sounds[chord].play()
            self.current = chord
