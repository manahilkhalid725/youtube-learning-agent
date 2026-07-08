from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url: str) -> str:
    """
    Extract the YouTube video ID from different URL formats.
    """

    if "watch?v=" in url:
        return url.split("watch?v=")[1].split("&")[0]

    if "youtu.be/" in url:
        return url.split("youtu.be/")[1].split("?")[0]

    return url


def get_transcript(video_url: str) -> str:
    """
    Fetch transcript text for a YouTube video.
    """

    try:
        video_id = extract_video_id(video_url)

        api = YouTubeTranscriptApi()

        transcript = api.fetch(video_id)

        text = " ".join(snippet.text for snippet in transcript)

        return text

    except Exception as e:
        return f"Transcript unavailable: {str(e)}"