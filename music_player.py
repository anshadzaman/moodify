import pygame
import os
import random
import time

# Initialize pygame mixer
pygame.mixer.init()

current_emotion = ""

while True:

    # Read emotion
    try:
        with open("emotion.txt", "r") as f:
            emotion = f.read().strip()

    except:
        emotion = "neutral"

    # If emotion changes
    if emotion != current_emotion:

        current_emotion = emotion

        # Stop previous song
        pygame.mixer.music.stop()

        # Mood folder
        folder = f"songs/{emotion}"

        # Check folder exists
        if os.path.exists(folder):

            songs = os.listdir(folder)

            if songs:

                # Pick random song
                song = random.choice(songs)

                song_path = os.path.join(folder, song)

                # Load and play
                pygame.mixer.music.load(song_path)
                pygame.mixer.music.play()

                print(f"Playing {song} for mood: {emotion}")

    time.sleep(2)