from llm.gemini import ask_gemini


def summarize_transcript(transcript: str) -> str:

    prompt = f"""
You are an expert programming instructor.

Summarize the following YouTube transcript.

Structure your response as follows:

# Overview

Write a concise overview.

# Key Concepts

List the important concepts in bullet points.

# Important Takeaways

Explain the most important things the learner should remember.

# Next Steps

Suggest what the learner should study after finishing this lesson.

Transcript:

{transcript}
"""

    return ask_gemini(prompt)