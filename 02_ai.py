import os
from dotenv import load_dotenv
from groq import Groq


# Load environment variables from .env
load_dotenv()


# Get Groq API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. "
        "Make sure it is present in your .env file."
    )


# Create Groq client
client = Groq(api_key=api_key)


command = """
[20:30, 12/6/2026] Naruto: jo sunke coding ho sake?
[20:30, 12/6/2026] Rafat Sis: https://www.youtube.com/watch?v=DzmG-4-OASQ
[20:30, 12/6/2026] Rafat Sis: ye
[20:30, 12/6/2026] Rafat Sis: https://www.youtube.com/watch?v=DzmG-4-OASQ
[20:30, 12/6/2026] Rafat Sis: ye
[20:30, 12/6/2026] Rafat Sis: https://www.youtube.com/watch?v=DzmG-4-OASQ
[20:31, 12/6/2026] Naruto: This is hindi
[20:31, 12/6/2026] Naruto: send me some english songs
[20:31, 12/6/2026] Naruto: but wait
[20:31, 12/6/2026] Naruto: this song is amazing
[20:31, 12/6/2026] Naruto: so I will stick to it
[20:31, 12/6/2026] Naruto: send me some english song also
[20:31, 12/6/2026] Rafat Sis: hold on
[20:31, 12/6/2026] Naruto: I know what you are about to send
[20:32, 12/6/2026] Naruto: 😂😂
[20:32, 12/6/2026] Rafat Sis: https://www.youtube.com/watch?v=ar-3chBG4NU
ye hindi English mix hai but best hai
[20:33, 12/6/2026] Naruto: okok
[20:33, 12/6/2026] Rafat Sis: Haan
"""


# Ask the AI to generate a response
completion = client.chat.completions.create(
    model="llama-3.3-70b-versatile",

    messages=[
        {
            "role": "system",
            "content": """
You are Naruto, a person from India who speaks
both Hindi and English.

You are a coder and have a funny, sarcastic personality.

Analyze the chat history and generate the next
natural chat response.

Your response should:
- Be funny
- Be short
- Primarily speak English.
- Use Hindi only when it naturally fits the conversation.
- Do not force Hindi-English mixing.
- Roast the person playfully when appropriate
- Feel like a real WhatsApp message
- Never explain the joke
- Return ONLY the message
"""
        },
        {
            "role": "user",
            "content": command
        }
    ],

    temperature=0.9,
    max_completion_tokens=100
)


# Get AI response
response = completion.choices[0].message.content.strip()


print("\n==============================")
print("       NARUTO AI")
print("==============================")
print(response)
print("==============================")