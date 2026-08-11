# 🤖 Naruto AI Auto-Reply Bot

An AI-powered WhatsApp auto-reply bot built with **Python, PyAutoGUI, Pyperclip, Groq, and Llama 3.3 70B**.

The bot automatically monitors a WhatsApp conversation, detects new messages from a specific user, analyzes recent chat context, generates a humorous Naruto-style response using Llama 3.3 70B, and sends the response automatically through WhatsApp Web.

---

## ✨ Features

* 🤖 **AI-Powered Responses** — Generates contextual replies using Llama 3.3 70B through Groq.
* 💬 **WhatsApp Automation** — Interacts with WhatsApp Web using PyAutoGUI.
* 🧠 **Conversation Context** — Uses the latest 8 messages to generate relevant responses.
* 🎯 **Target User Detection** — Responds only when the configured target user sends a new message.
* ⏱️ **Timestamp Validation** — Prevents the bot from responding to older messages.
* 🔁 **Duplicate Protection** — Prevents replying to the same message multiple times.
* 📋 **Clipboard Automation** — Uses Pyperclip to copy and paste chat content.
* 📝 **Multiline Message Parsing** — Handles messages containing multiple lines.
* 😂 **Naruto Personality** — Produces funny, sarcastic, playful, and slightly savage responses.
* 🛡️ **Safety Countdown** — Provides a 5-second delay before sending a generated response.
* 🧪 **Test Mode** — Supports generating responses without actually sending them.
* 🔐 **Environment Variables** — API credentials are stored outside the source code.

---

## 🏗️ How It Works

```text
                    WhatsApp Web
                         │
                         ▼
                 ┌───────────────┐
                 │   PyAutoGUI   │
                 │ Select Chat   │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │   Pyperclip   │
                 │ Copy Messages │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │ Message Parser│
                 └───────┬───────┘
                         │
                         ▼
                  New Message?
                         │
                         ▼
                 Target User?
                         │
                         ▼
                  Last 8 Messages
                         │
                         ▼
                ┌─────────────────┐
                │  Llama 3.3 70B  │
                │    via Groq     │
                └────────┬────────┘
                         │
                         ▼
                  Naruto Response
                         │
                         ▼
                  Safety Countdown
                         │
                         ▼
                 PyAutoGUI + Paste
                         │
                         ▼
                    Press Enter
                         │
                         ▼
                  WhatsApp Reply
```

---

## 🧰 Tech Stack

| Technology        | Purpose                         |
| ----------------- | ------------------------------- |
| **Python**        | Core programming language       |
| **PyAutoGUI**     | Mouse and keyboard automation   |
| **Pyperclip**     | Clipboard operations            |
| **Groq API**      | AI inference                    |
| **Llama 3.3 70B** | Response generation             |
| **python-dotenv** | Environment variable management |
| **WhatsApp Web**  | Chat interface                  |

---

## 📁 Project Structure

```text
naruto-ai-auto-reply-bot/
│
├── 01_get_cursor.py      # Coordinate setup utility
├── 03_bot.py             # Main AI auto-reply bot
├── 04_test_chat.py       # WhatsApp chat-copy testing
├── 05_test_send.py       # WhatsApp message-send testing
├── requirements.txt      # Python dependencies
├── .gitignore            # Prevents secrets and cache files
├── README.md             # Project documentation
└── .env                  # API key (DO NOT COMMIT)
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/naruto-ai-auto-reply-bot.git
cd naruto-ai-auto-reply-bot
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

Or install them manually:

```powershell
pip install pyautogui pyperclip python-dotenv groq
```

---

## 🔑 API Configuration

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

The bot uses the Groq API to access the Llama 3.3 70B model.

### ⚠️ Security

**Never commit your `.env` file or expose your API key publicly.**

Your `.gitignore` should contain:

```gitignore
.env
__pycache__/
*.pyc
*.pyo
*.log
```

---

## 🖥️ Running the Bot

### Start WhatsApp Web

1. Open WhatsApp Web.
2. Open the target conversation.
3. Make sure several messages are visible.
4. Keep the browser window in the same position.
5. Do not move or resize the window while the bot is running.

### Start the bot

```powershell
python 03_bot.py
```

The bot will ask you to confirm that WhatsApp is ready.

After the startup baseline is created, existing messages will **not** trigger an automatic response.

---

## 🧪 Test Utilities

### Test mouse coordinates

```powershell
python 01_get_cursor.py
```

This utility helps identify screen coordinates used by PyAutoGUI.

### Test chat extraction

```powershell
python 04_test_chat.py
```

This verifies that WhatsApp messages can be selected and copied to the clipboard.

### Test message sending

```powershell
python 05_test_send.py
```

This verifies that the bot can click the WhatsApp input, paste a message, and send it.

---

## 🛡️ Message Safety Logic

The bot includes several protections to reduce accidental replies.

### Startup baseline

When the bot starts, it records the latest existing message.

```text
Existing message → ignored
New message      → processed
```

### Timestamp validation

If WhatsApp accidentally returns an older section of the conversation, the bot compares timestamps and ignores messages that are not newer.

```text
Newer message → process
Older message → ignore
```

### Duplicate detection

Each message is assigned a unique hash based on:

```text
date + time + sender + message
```

This prevents the same message from being processed repeatedly.

---

## 🎭 Naruto AI Personality

The system prompt instructs the model to behave like a humorous friend:

* Funny
* Sarcastic
* Playful
* Slightly savage
* Friendly
* Natural
* Short responses
* Occasional emojis
* Natural Hindi/English usage

Example:

```text
Friend:
"bro I'm sending you another reel 😂"

Naruto:
"bhai Instagram ka ambassador ban gaya hai kya 😂"
```

---

## 🔄 Response Workflow

```text
1. Monitor WhatsApp
        ↓
2. Select visible conversation
        ↓
3. Copy chat to clipboard
        ↓
4. Parse WhatsApp messages
        ↓
5. Identify latest message
        ↓
6. Check timestamp
        ↓
7. Check sender
        ↓
8. Extract last 8 messages
        ↓
9. Send context to Llama 3.3 70B
        ↓
10. Generate Naruto response
        ↓
11. Wait 5 seconds
        ↓
12. Paste response
        ↓
13. Press Enter
```

---

## ⚠️ Limitations

This project uses **screen-based automation**, so it depends on the WhatsApp Web interface and fixed screen coordinates.

The bot may require coordinate recalibration if:

* Screen resolution changes
* Browser window moves
* Browser zoom changes
* WhatsApp Web UI changes
* Chat layout changes
* Display scaling changes

The project is intended primarily as an **AI automation and learning project**, rather than a production-grade messaging system.

---

## 🚀 Future Improvements

Possible improvements include:

* [ ] Replace screen-coordinate automation with a more robust interface
* [ ] Add persistent conversation memory
* [ ] Support multiple target users
* [ ] Add configurable AI personalities
* [ ] Add a web dashboard
* [ ] Add response history and logging
* [ ] Add configurable response delay
* [ ] Add better message-change detection
* [ ] Add automated coordinate calibration
* [ ] Add voice-message support
* [ ] Add multilingual response modes
* [ ] Add configurable AI models

---

## 📸 Demo

> Add screenshots or a short demo GIF here showing the bot detecting a message and generating a response.

Example:

```text
WhatsApp Message
       ↓
Rafat Sis: "bro kya kar raha hai?"
       ↓
Naruto AI
       ↓
"coding kar raha tha, tumne notification
bhej ke career hi distract kar diya 😂"
```

---

## 🎓 Learning Outcomes

This project demonstrates practical experience with:

* Python automation
* GUI automation
* Clipboard automation
* Regular expressions
* Text parsing
* API integration
* Large Language Models
* Prompt engineering
* Conversational context handling
* Event/message detection
* Error handling
* Environment variables
* Git and GitHub

---

## 👨‍💻 Author

**Asir Rafique**

Computer Science & Engineering | Full-Stack & AI Developer

* GitHub: https://github.com/asirrafique
* Portfolio: https://portfolio-asir3.vercel.app/

---
