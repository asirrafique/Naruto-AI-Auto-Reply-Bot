import os
import re
import time
import hashlib
from datetime import datetime

import pyautogui
import pyperclip

from dotenv import load_dotenv
from groq import Groq


# ============================================================
# CONFIGURATION
# ============================================================

TARGET_USER = "Rafat Sis"

CHECK_INTERVAL = 5
CONTEXT_MESSAGES = 8

# False = LIVE MODE
# True  = generate only, don't send
TEST_MODE = False

# Safety delay before sending
SEND_COUNTDOWN = 5


# ============================================================
# WHATSAPP COORDINATES
# ============================================================
#
# IMPORTANT:
# These coordinates cover the LARGE visible WhatsApp
# conversation area.
#
# Do NOT use the old:
# (770, 551) -> (791, 613)
#
# That selection area was too small.
#

CHAT_SELECT_START = (717, 240)
CHAT_SELECT_END = (1833, 898)

# Already verified by 05_test_send.py
CHAT_INPUT = (967, 983)


# ============================================================
# LOAD GROQ
# ============================================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:

    raise ValueError(
        "\nGROQ_API_KEY was not found.\n\n"
        "Your .env should contain:\n"
        "GROQ_API_KEY=your_groq_api_key\n"
    )


client = Groq(
    api_key=api_key
)


# ============================================================
# WHATSAPP MESSAGE REGEX
# ============================================================

MESSAGE_PATTERN = re.compile(
    r"^\["
    r"(\d{1,2}:\d{2}\s?(?:am|pm))"
    r",\s*"
    r"(\d{1,2}/\d{1,2}/\d{4})"
    r"\]\s*"
    r"(.*?):\s*"
    r"(.*)$",
    re.IGNORECASE
)


# ============================================================
# PARSE WHATSAPP MESSAGES
# ============================================================

def parse_messages(chat_log):

    messages = []

    current_message = None

    for raw_line in chat_log.splitlines():

        line = raw_line.strip()

        if not line:
            continue

        match = MESSAGE_PATTERN.match(line)

        # ----------------------------------------------------
        # NEW WHATSAPP MESSAGE
        # ----------------------------------------------------

        if match:

            if current_message is not None:

                messages.append(
                    current_message
                )

            current_message = {

                "time": match.group(1).strip(),

                "date": match.group(2).strip(),

                "sender": match.group(3).strip(),

                "text": match.group(4).strip()
            }

        # ----------------------------------------------------
        # CONTINUATION OF MULTI-LINE MESSAGE
        # ----------------------------------------------------

        else:

            if current_message is not None:

                if current_message["text"]:

                    current_message["text"] += (
                        "\n" + line
                    )

                else:

                    current_message["text"] = line


    # Save final message

    if current_message is not None:

        messages.append(
            current_message
        )


    return messages


# ============================================================
# GET MESSAGE DATETIME
# ============================================================

def get_message_datetime(message):

    try:

        return datetime.strptime(
            f"{message['date']} {message['time']}",
            "%d/%m/%Y %I:%M %p"
        )

    except ValueError:

        return None


# ============================================================
# MESSAGE UNIQUE ID
# ============================================================

def get_message_id(message):

    raw = (
        f"{message['date']}|"
        f"{message['time']}|"
        f"{message['sender']}|"
        f"{message['text']}"
    )

    return hashlib.sha256(
        raw.encode("utf-8")
    ).hexdigest()


# ============================================================
# GET LAST N MESSAGES
# ============================================================

def get_recent_context(
    messages,
    count=CONTEXT_MESSAGES
):

    recent = messages[-count:]

    context = []

    for message in recent:

        text = message["text"].strip()

        if not text:
            continue

        context.append(
            f"[{message['time']}, "
            f"{message['date']}] "
            f"{message['sender']}: "
            f"{text}"
        )

    return "\n".join(context)


# ============================================================
# GET WHATSAPP CHAT
# ============================================================

def get_chat_history():

    print(
        "[BOT] Selecting chat..."
    )


    # --------------------------------------------------------
    # CLEAR CLIPBOARD
    # --------------------------------------------------------

    pyperclip.copy("")

    time.sleep(0.5)


    # --------------------------------------------------------
    # MOVE TO START
    # --------------------------------------------------------

    pyautogui.moveTo(
        CHAT_SELECT_START[0],
        CHAT_SELECT_START[1],
        duration=0.5
    )

    time.sleep(0.5)


    # --------------------------------------------------------
    # DRAG ACROSS CHAT
    # --------------------------------------------------------

    pyautogui.dragTo(
        CHAT_SELECT_END[0],
        CHAT_SELECT_END[1],
        duration=2,
        button="left"
    )

    time.sleep(1)


    # --------------------------------------------------------
    # COPY
    # --------------------------------------------------------

    pyautogui.hotkey(
        "ctrl",
        "c"
    )

    time.sleep(2)


    # --------------------------------------------------------
    # READ CLIPBOARD
    # --------------------------------------------------------

    chat_history = pyperclip.paste()


    # --------------------------------------------------------
    # DEBUG
    # --------------------------------------------------------

    print(
        f"[BOT] Clipboard characters: "
        f"{len(chat_history)}"
    )


    if chat_history.strip():

        print(
            "[BOT] Clipboard copy successful."
        )

    else:

        print(
            "[BOT] Clipboard is EMPTY."
        )


    return chat_history


# ============================================================
# GENERATE AI RESPONSE
# ============================================================

def generate_response(
    chat_context
):

    print(
        "[AI] Generating Naruto response..."
    )


    try:

        completion = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                # ------------------------------------------------
                # SYSTEM
                # ------------------------------------------------

                {
                    "role": "system",

                    "content": """
You are Naruto, a funny Indian coder
chatting with a friend on WhatsApp.

You speak English and Hindi.

PERSONALITY:
- Funny
- Sarcastic
- Playful
- Slightly savage
- Friendly
- Natural
- Occasionally use emojis
- Primarily English
- Hindi only when natural
- Never force Hinglish

YOUR TASK:

Generate the NEXT WhatsApp reply.

IMPORTANT RULES:

1. Respond ONLY to the LAST message.
2. Previous messages are only context.
3. Never respond to an older message.
4. Do not invent facts.
5. Do not assume things that aren't in the chat.
6. Keep the response short.
7. Usually 1 or 2 sentences.
8. Sound like a real person.
9. You can playfully roast friends.
10. Use emojis occasionally.
11. Don't explain your response.
12. Don't mention AI.
13. Don't include timestamps.
14. Don't include the sender's name.
15. Don't use quotation marks.
16. Output ONLY the message to send.
"""
                },

                # ------------------------------------------------
                # CHAT
                # ------------------------------------------------

                {
                    "role": "user",

                    "content": chat_context
                }
            ],

            temperature=0.9,

            max_completion_tokens=100
        )


        response = (
            completion
            .choices[0]
            .message
            .content
            .strip()
        )


        return response


    except Exception as error:

        print(
            f"[AI ERROR] {error}"
        )

        return None


# ============================================================
# SEND WHATSAPP MESSAGE
# ============================================================

def send_message(
    message
):

    print()

    print(
        "==================================="
    )

    print(
        "[SEND] Preparing to send:"
    )

    print(
        message
    )

    print(
        "==================================="
    )


    # --------------------------------------------------------
    # COUNTDOWN
    # --------------------------------------------------------

    print()

    print(
        f"[SEND] Sending in "
        f"{SEND_COUNTDOWN} seconds..."
    )

    print(
        "[SEND] Press CTRL+C to cancel."
    )


    try:

        for remaining in range(
            SEND_COUNTDOWN,
            0,
            -1
        ):

            print(
                f"[SEND] {remaining}"
            )

            time.sleep(1)


    except KeyboardInterrupt:

        print()

        print(
            "[SEND] ❌ Cancelled."
        )

        return False


    # --------------------------------------------------------
    # COPY RESPONSE
    # --------------------------------------------------------

    pyperclip.copy(
        message
    )

    time.sleep(0.5)


    # --------------------------------------------------------
    # CLICK INPUT
    # --------------------------------------------------------

    pyautogui.click(
        CHAT_INPUT[0],
        CHAT_INPUT[1]
    )

    time.sleep(1)


    # --------------------------------------------------------
    # PASTE
    # --------------------------------------------------------

    pyautogui.hotkey(
        "ctrl",
        "v"
    )

    time.sleep(1)


    # --------------------------------------------------------
    # SEND
    # --------------------------------------------------------

    pyautogui.press(
        "enter"
    )


    print()

    print(
        "✅ [BOT] Message sent!"
    )

    return True


# ============================================================
# HEADER
# ============================================================

print()

print(
    "==================================="
)

print(
    "       NARUTO AI AUTO-REPLY"
)

print(
    "==================================="
)

print(
    f"Target User : {TARGET_USER}"
)

print(
    "AI Model    : Llama 3.3 70B"
)

print(
    f"Context     : Last "
    f"{CONTEXT_MESSAGES} messages"
)

if TEST_MODE:

    print(
        "MODE        : TEST MODE"
    )

    print(
        "Sending     : DISABLED"
    )

else:

    print(
        "MODE        : LIVE MODE"
    )

    print(
        "Sending     : ENABLED"
    )

print(
    f"Countdown   : {SEND_COUNTDOWN} seconds"
)

print(
    "==================================="
)


# ============================================================
# WHATSAPP READY CHECK
# ============================================================

print()

print(
    "Make sure:"
)

print(
    "1. WhatsApp Web is open"
)

print(
    "2. Rafat Sis chat is open"
)

print(
    "3. Several messages are visible"
)

print(
    "4. The chat area is not covered"
)

print(
    "5. Do NOT switch windows while bot runs"
)

print()

input(
    "Press ENTER when ready..."
)


# ============================================================
# CREATE STARTUP BASELINE
# ============================================================

print()

print(
    "[STARTUP] Creating message baseline..."
)


baseline_ready = False


while not baseline_ready:

    try:

        initial_chat = (
            get_chat_history()
        )


        # ----------------------------------------------------
        # EMPTY CLIPBOARD
        # ----------------------------------------------------

        if not initial_chat.strip():

            print()

            print(
                "[STARTUP] Could not copy "
                "WhatsApp chat."
            )

            print(
                "[STARTUP] Check that the "
                "WhatsApp chat is visible."
            )

            print(
                "[STARTUP] Retrying in 3 seconds..."
            )

            time.sleep(3)

            continue


        # ----------------------------------------------------
        # PARSE
        # ----------------------------------------------------

        initial_messages = (
            parse_messages(
                initial_chat
            )
        )


        # ----------------------------------------------------
        # VALID MESSAGES
        # ----------------------------------------------------

        valid_initial_messages = [

            message

            for message in initial_messages

            if (
                message["text"].strip()
                and
                get_message_datetime(
                    message
                ) is not None
            )
        ]


        # ----------------------------------------------------
        # PARSE FAILURE
        # ----------------------------------------------------

        if not valid_initial_messages:

            print()

            print(
                "[STARTUP] Could not find "
                "valid WhatsApp messages."
            )

            print(
                "[STARTUP] Retrying in 3 seconds..."
            )

            time.sleep(3)

            continue


        # ----------------------------------------------------
        # LATEST BASELINE
        # ----------------------------------------------------

        latest_initial = (
            valid_initial_messages[-1]
        )


        last_processed_message_id = (
            get_message_id(
                latest_initial
            )
        )


        last_processed_datetime = (
            get_message_datetime(
                latest_initial
            )
        )


        # ----------------------------------------------------
        # SHOW BASELINE
        # ----------------------------------------------------

        print()

        print(
            "[STARTUP] Baseline established."
        )

        print(
            f"[STARTUP] Sender : "
            f"{latest_initial['sender']}"
        )

        print(
            f"[STARTUP] Date   : "
            f"{latest_initial['date']}"
        )

        print(
            f"[STARTUP] Time   : "
            f"{latest_initial['time']}"
        )

        print(
            f"[STARTUP] Message: "
            f"{latest_initial['text']}"
        )

        print()

        print(
            "[STARTUP] Existing message "
            "will NOT trigger a reply."
        )


        baseline_ready = True


    except KeyboardInterrupt:

        print()

        print(
            "Bot stopped by user."
        )

        raise SystemExit


# ============================================================
# START MONITORING
# ============================================================

print()

print(
    "[BOT] Monitoring started..."
)


# ============================================================
# MAIN LOOP
# ============================================================

while True:

    try:

        # ----------------------------------------------------
        # WAIT
        # ----------------------------------------------------

        time.sleep(
            CHECK_INTERVAL
        )


        print()

        print(
            "[SCAN] Checking chat..."
        )


        # ----------------------------------------------------
        # COPY CHAT
        # ----------------------------------------------------

        chat_history = (
            get_chat_history()
        )


        # ----------------------------------------------------
        # EMPTY
        # ----------------------------------------------------

        if not chat_history.strip():

            print(
                "[INFO] No WhatsApp messages "
                "detected."
            )

            continue


        # ----------------------------------------------------
        # PARSE
        # ----------------------------------------------------

        messages = (
            parse_messages(
                chat_history
            )
        )


        if not messages:

            print(
                "[INFO] Could not parse "
                "WhatsApp messages."
            )

            continue


        # ----------------------------------------------------
        # VALID MESSAGES
        # ----------------------------------------------------

        valid_messages = [

            message

            for message in messages

            if (
                message["text"].strip()
                and
                get_message_datetime(
                    message
                ) is not None
            )
        ]


        if not valid_messages:

            print(
                "[INFO] No valid WhatsApp "
                "messages found."
            )

            continue


        # ----------------------------------------------------
        # LATEST MESSAGE
        # ----------------------------------------------------

        latest_message = (
            valid_messages[-1]
        )


        latest_datetime = (
            get_message_datetime(
                latest_message
            )
        )


        latest_message_id = (
            get_message_id(
                latest_message
            )
        )


        # ----------------------------------------------------
        # DISPLAY
        # ----------------------------------------------------

        print()

        print(
            "---------- LATEST MESSAGE ----------"
        )

        print(
            f"Sender : "
            f"{latest_message['sender']}"
        )

        print(
            f"Time   : "
            f"{latest_message['time']}"
        )

        print(
            f"Date   : "
            f"{latest_message['date']}"
        )

        print(
            f"Message: "
            f"{latest_message['text']}"
        )

        print(
            "------------------------------------"
        )


        # ====================================================
        # DUPLICATE CHECK
        # ====================================================

        if (
            latest_message_id
            == last_processed_message_id
        ):

            print(
                "[INFO] Latest message "
                "already processed."
            )

            continue


        # ====================================================
        # TIMESTAMP CHECK
        # ====================================================

        if (
            latest_datetime is not None
            and
            last_processed_datetime is not None
        ):

            if (
                latest_datetime
                <= last_processed_datetime
            ):

                print(
                    "[INFO] Message is older "
                    "than or equal to the "
                    "last processed message."
                )

                continue


        # ====================================================
        # NEW MESSAGE
        # ====================================================

        print(
            "[NEW] Newer message detected!"
        )


        # ====================================================
        # SENDER CHECK
        # ====================================================

        sender = (
            latest_message["sender"]
        )


        if (
            sender.lower()
            != TARGET_USER.lower()
        ):

            print(
                f"[INFO] Last sender is "
                f"{sender}."
            )

            print(
                f"[INFO] Waiting for "
                f"{TARGET_USER}."
            )


            # Remember newer message
            last_processed_message_id = (
                latest_message_id
            )

            last_processed_datetime = (
                latest_datetime
            )

            continue


        # ====================================================
        # RAFAT DETECTED
        # ====================================================

        print()

        print(
            f"[DETECTED] New message from "
            f"{TARGET_USER}!"
        )


        # ====================================================
        # AI CONTEXT
        # ====================================================

        chat_context = (
            get_recent_context(
                valid_messages,
                CONTEXT_MESSAGES
            )
        )


        print()

        print(
            "---------- AI CONTEXT ----------"
        )

        print(
            chat_context
        )

        print(
            "--------------------------------"
        )


        # ====================================================
        # AI RESPONSE
        # ====================================================

        response = (
            generate_response(
                chat_context
            )
        )


        # ----------------------------------------------------
        # AI FAILED
        # ----------------------------------------------------

        if not response:

            print(
                "[AI] No response generated."
            )

            continue


        # ====================================================
        # SHOW RESPONSE
        # ====================================================

        print()

        print(
            "---------- NARUTO ----------"
        )

        print(
            response
        )

        print(
            "-----------------------------"
        )


        # ====================================================
        # MARK PROCESSED
        # ====================================================

        last_processed_message_id = (
            latest_message_id
        )

        last_processed_datetime = (
            latest_datetime
        )


        # ====================================================
        # TEST MODE
        # ====================================================

        if TEST_MODE:

            print(
                "[TEST MODE] Response generated "
                "but NOT sent."
            )

            continue


        # ====================================================
        # LIVE MODE
        # ====================================================

        send_message(
            response
        )


    # ========================================================
    # CTRL+C
    # ========================================================

    except KeyboardInterrupt:

        print()

        print(
            "Bot stopped by user."
        )

        break


    # ========================================================
    # OTHER ERRORS
    # ========================================================

    except Exception as error:

        print()

        print(
            "[ERROR]",
            error
        )

        print(
            "[INFO] Retrying in 5 seconds..."
        )

        time.sleep(5)