import asyncio
import os

from google import genai
from google.genai import types

from faq import build_system_prompt

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
SYSTEM_PROMPT = build_system_prompt()
MODEL = "gemini-2.5-flash"


async def ask_gemini(user_message: str) -> str:
    try:
        response = await asyncio.to_thread(
            client.models.generate_content,
            model=MODEL,
            contents=user_message,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.3,
                max_output_tokens=300,
            ),
        )
        return response.text
    except Exception:
        return "Кешіріңіз, қазір жауап бере алмаймын. +7 (727) 123-45-67 нөміріне қоңырау шалыңыз."
