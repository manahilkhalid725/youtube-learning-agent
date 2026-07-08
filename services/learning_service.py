from tools.youtube_search import search_youtube
from tools.transcript import get_transcript
from tools.summarizer import summarize_transcript

from agent.state import AgentState


class LearningService:

    def learn_topic(self, topic: str, state: AgentState) -> AgentState:

        # ----------------------------
        # Step 1: Search YouTube
        # ----------------------------
        videos = search_youtube(topic)

        if not videos:
            raise Exception("No videos found.")

        # ----------------------------
        # Step 2: Select Best Video
        # ----------------------------
        best_video = videos[0]

        # ----------------------------
        # Step 3: Get Transcript
        # ----------------------------
        transcript = get_transcript(best_video.url)

        # ----------------------------
        # Step 4: Summarize Transcript
        # ----------------------------
        summary = summarize_transcript(transcript)

        # ----------------------------
        # Step 5: Update Agent State
        # ----------------------------
        state.topic = topic
        state.video = best_video
        state.transcript = transcript
        state.summary = summary

        state.history.append(
            f"Learned topic: {topic}"
        )

        # ----------------------------
        # Return Updated State
        # ----------------------------
        return state