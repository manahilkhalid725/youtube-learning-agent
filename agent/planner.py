import json

from llm.gemini import ask_gemini
from llm.parser import parse_json

class Planner:

    def decide(self, user_input):

        prompt = f"""
You are an AI planner.

Your job is NOT to answer the user.

Your job is ONLY to decide which tool to use.

Available tools:

1. youtube_search
Use when the user wants to:
- learn something
- find tutorials
- find courses
- search YouTube
- watch videos

2. chat
Use for everything else.

Return ONLY valid JSON.

Example:

{{
    "tool":"youtube_search",
    "query":"Python tutorial"
}}

OR

{{
    "tool":"chat",
    "query":"What is AI?"
}}

User:

{user_input}
"""

        response = ask_gemini(prompt)

        return parse_json(response)