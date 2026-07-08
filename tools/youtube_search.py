from yt_dlp import YoutubeDL

from models.video import Video


def search_youtube(query: str, limit: int = 5):

    ydl_opts = {
        "quiet": True,
        "extract_flat": True,
    }

    with YoutubeDL(ydl_opts) as ydl:

        results = ydl.extract_info(
            f"ytsearch{limit}:{query}",
            download=False
        )

    videos = []

    for entry in results["entries"]:

        videos.append(

            Video(

                id=entry.get("id"),

                title=entry.get("title"),

                channel=entry.get("channel"),

                duration=entry.get("duration"),

                views=entry.get("view_count"),

                url=f"https://www.youtube.com/watch?v={entry.get('id')}"
            )
        )

    return videos