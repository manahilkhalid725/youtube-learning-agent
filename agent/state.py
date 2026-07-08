from dataclasses import dataclass, field
from typing import Optional, List

from models.video import Video


@dataclass
class AgentState:

    # Current learning topic
    topic: Optional[str] = None

    # Best selected video
    video: Optional[Video] = None

    # Transcript text
    transcript: Optional[str] = None

    # AI Summary
    summary: Optional[str] = None

    # Notes
    notes: Optional[str] = None

    # Quiz
    quiz: Optional[List] = field(default_factory=list)

    # Conversation History
    history: List[str] = field(default_factory=list)