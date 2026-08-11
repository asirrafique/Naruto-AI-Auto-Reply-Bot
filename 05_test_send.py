import time
import pyautogui
import pyperclip


CHAT_INPUT = (967, 983)

TEST_MESSAGE = "Naruto test message 😎"


print("===================================")
print("       WHATSAPP SEND TEST")
print("===================================")

print()
print("Open the Rafat Sis WhatsApp chat.")
print("Make sure the chat input box is visible.")
print()
print("The test message will be:")
print()
print(TEST_MESSAGE)
print()

input("Press ENTER when ready...")

print()
print("[1] Clicking WhatsApp input...")

pyautogui.click(*CHAT_INPUT)

time.sleep(1)

print("[2] Copying test message...")

pyperclip.copy(TEST_MESSAGE)

time.sleep(0.5)

print("[3] Pasting...")

pyautogui.hotkey("ctrl", "v")

time.sleep(1)

print()
print("[4] MESSAGE IS NOW IN INPUT BOX")
print()
print("Check WhatsApp.")
print("DO NOT press Enter yet.")
print()

choice = input(
    "Press Y + ENTER to send, anything else to cancel: "
)

if choice.lower() == "y":

    print("[5] Sending...")

    pyautogui.press("enter")

    print()
    print("✅ Test message sent!")

else:

    print()
    print("❌ Sending cancelled.")

print()
print("Test finished.")