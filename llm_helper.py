import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_email(user_request):
    prompt = f"""
You are an AI Email Assistant.

Generate a professional email based on the user's request.

User Request:
{user_request}

Return ONLY in this format:

Subject: <subject>

Body:
<body>
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5
    )

    return response.choices[0].message.content


def split_email(response_text):
    subject = ""
    body = ""

    if "Body:" in response_text:
        parts = response_text.split("Body:")
        subject = parts[0].replace("Subject:", "").strip()
        body = parts[1].strip()
    else:
        body = response_text

    return subject, body