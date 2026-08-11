import pyautogui
import pyperclip
import time


CHAT_SELECT_START = (770, 551)
CHAT_SELECT_END = (791, 613)


print("===================================")
print("       CHAT COPY TEST")
print("===================================")

print("Open the Rafat Sis WhatsApp chat.")
print("Make sure the messages you want to copy are visible.")
print()
print("Starting in 5 seconds...")

time.sleep(5)

print("[1] Moving to chat START...")

pyautogui.moveTo(
    *CHAT_SELECT_START,
    duration=1
)

time.sleep(1)

print("[2] Selecting chat text...")

pyautogui.dragTo(
    *CHAT_SELECT_END,
    duration=2,
    button="left"
)

time.sleep(2)

print("[3] Copying...")

pyautogui.hotkey("ctrl", "c")

time.sleep(2)

print("[4] Reading clipboard...")

chat_history = pyperclip.paste()

print()
print("========== COPIED CHAT ==========")

if chat_history.strip():
    print(chat_history)
else:
    print("❌ NOTHING WAS COPIED")

print("=================================")

input("\nPress ENTER to exit...")