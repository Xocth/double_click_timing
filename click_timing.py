"""
Double Click Macro
Performs two clicks with adjustable delay between them.
Hotkey: F6 to trigger, F7 to stop/exit.
Requires: pip install pynput
"""

import time
import threading
from pynput import mouse, keyboard
from pynput.mouse import Button, Controller as MouseController
from pynput.keyboard import Key, Controller as KeyboardController, Listener as KeyboardListener

# --- CONFIG ---
CLICK_1_BUTTON = Button.left   # First click button (left/right/middle)
CLICK_2_BUTTON = Button.left   # Second click button
DELAY_BETWEEN_CLICKS = 0.5     # Seconds between click 1 and 2 # 500ms
TRIGGER_HOTKEY = Key.f6        # Key to trigger the double click
EXIT_HOTKEY = Key.esc           # Key to exit the program

mouse_ctrl = MouseController()
running = True


def do_double_click():
    """Perform click 1, wait, then click 2 at the current cursor position."""
    mouse_ctrl.click(CLICK_1_BUTTON)
    time.sleep(DELAY_BETWEEN_CLICKS)
    mouse_ctrl.click(CLICK_2_BUTTON)
    print(f"[Macro] Click 1 → wait {DELAY_BETWEEN_CLICKS}s → Click 2")


def on_press(key):
    global running

    if key == TRIGGER_HOTKEY:
        # Run in a thread so it doesn't block the listener
        threading.Thread(target=do_double_click, daemon=True).start()

    elif key == EXIT_HOTKEY:
        print(f"[Macro] {EXIT_HOTKEY} pressed. Exiting...")
        running = False
        return False  # Stops the listener


def main():
    print("=" * 50)
    print("  Double Click Macro")
    print("=" * 50)
    print(f"  Trigger key   : F6")
    print(f"  Exit key      : {EXIT_HOTKEY}")
    print(f"  Click 1       : {CLICK_1_BUTTON.name} mouse button")
    print(f"  Click 2       : {CLICK_2_BUTTON.name} mouse button")
    print(f"  Delay between : {DELAY_BETWEEN_CLICKS * 1000:.0f}ms")
    print("=" * 50)
    print("  Listening... Press F6 to trigger, Escape to exit.\n")

    with KeyboardListener(on_press=on_press) as listener:
        listener.join()


if __name__ == "__main__":
    main()