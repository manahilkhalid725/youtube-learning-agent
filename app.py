import streamlit as st

from agent.controller import Agent
from utils.formatter import format_duration, format_views
from agent.state import AgentState

# ----------------------------
# Initialize Agent
# ----------------------------
agent = Agent()

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="YouTube Learning Agent",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 YouTube Learning Agent")
st.write("Ask me anything or tell me what you'd like to learn!")

# ----------------------------
# User Input
# ----------------------------
query = st.text_input(
    "What do you want to learn?"
)

# ----------------------------
# Ask Agent
# ----------------------------
if st.button("Ask Agent"):

    if not query.strip():
        st.warning("Please enter a topic.")
        st.stop()

    with st.spinner("Thinking..."):

        answer = agent.run(query)

    # ------------------------------------------------
    # Learning workflow (Search -> Transcript -> Summary)
    # ------------------------------------------------
    if isinstance(answer, AgentState):

        video = answer.video

        st.success("Learning package generated successfully!")

        st.header("📺 Best Video")

        st.subheader(video.title)

        col1, col2 = st.columns(2)

        with col1:
            st.write(f"**Channel:** {video.channel}")
            st.write(f"**Duration:** {format_duration(video.duration)}")
            st.write(f"**Views:** {format_views(video.views)}")

        with col2:
            st.write(f"**Video URL:**")
            st.write(video.url)

        st.video(video.url)

        st.divider()

        st.header("📖 AI Summary")

        st.write(answer.summary)

        with st.expander("📄 View Full Transcript"):
            st.write(answer.transcript)

    # ------------------------------------------------
    # Gemini Normal Chat
    # ------------------------------------------------
    elif isinstance(answer, str):

        st.write(answer)

    # ------------------------------------------------
    # Error
    # ------------------------------------------------
    else:

        st.error("Something went wrong.")