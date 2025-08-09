# kb_logger.py
# Simple local key event logger for diagnosing your own keyboard.
# WARNING: Run only on devices you own. This script does NOT transmit data.

from pynput import keyboard
from datetime import datetime
import csv
import os
import sys
import signal

OUTFILE = "keylog.csv"

# create file with header if not exists
if not os.path.exists(OUTFILE):
    with open(OUTFILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp_iso", "event", "key_repr"])

def safe_write(event, key):
    ts = datetime.utcnow().isoformat() + "Z"
    kr = None
    try:
        if hasattr(key, "char"):
            kr = repr(key.char)
        else:
            kr = str(key)
    except Exception:
        kr = str(key)
    with open(OUTFILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([ts, event, kr])

def on_press(key):
    safe_write("press", key)
    # stop if Esc pressed
    try:
        if key == keyboard.Key.esc:
            return False
    except Exception:
        pass

def on_release(key):
    safe_write("release", key)

def handle_exit(sig, frame):
    print("\nStopping logger.")
    sys.exit(0)

if __name__ == "__main__":
    signal.signal(signal.SIGINT, handle_exit)
    print("Keyboard logger running. Press ESC to stop. Output:", OUTFILE)
    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()
