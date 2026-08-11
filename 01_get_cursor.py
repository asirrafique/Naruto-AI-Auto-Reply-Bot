import pyautogui

print("========================================")
print("       NARUTO COORDINATE SETUP")
print("========================================")
print()
print("Move your mouse to the requested location")
print("and press ENTER to capture it.")
print()


def capture(name):
    input(f"Move mouse to {name}, then press ENTER: ")

    position = pyautogui.position()

    print(f"{name}: ({position.x}, {position.y})")
    print()

    return position


chrome = capture("Chrome icon")
chat_start = capture("Chat selection START")
chat_end = capture("Chat selection END")
chat_input = capture("Chat input box")


print("========================================")
print("          YOUR COORDINATES")
print("========================================")
print(f"CHROME_ICON        = ({chrome.x}, {chrome.y})")
print(f"CHAT_SELECT_START  = ({chat_start.x}, {chat_start.y})")
print(f"CHAT_SELECT_END    = ({chat_end.x}, {chat_end.y})")
print(f"CHAT_INPUT         = ({chat_input.x}, {chat_input.y})")
print("========================================")