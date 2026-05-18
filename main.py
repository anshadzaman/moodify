import subprocess
import sys

# Run emotion detector
subprocess.Popen([sys.executable, "emotion_detector.py"])

# Run music player
subprocess.Popen([sys.executable, "music_player.py"])