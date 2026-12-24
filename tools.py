from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from yt_dlp import YoutubeDL
from youtube_transcript_api import YouTubeTranscriptApi


class YoutubeChannelSearchInput(BaseModel):
    topic: str = Field(
        ...,
        description="Topic to search for in the YouTube channel videos."
    )


class YoutubeChannelSearchTool(BaseTool):
    name: str = "YouTube Channel Search Tool"

    description: str = (
        "Search for relevant videos from Krish Naik's YouTube channel "
        "and retrieve their transcripts based on the given topic."
    )

    args_schema: type[BaseModel] = YoutubeChannelSearchInput

    def _run(self, topic: str) -> str:

        channel_url = "https://www.youtube.com/@krishnaik06/videos"

        ydl_opts = {
            "extract_flat": True,
            "quiet": True,
            "no_warnings": True,
            "playlistend": 50,
            "ignoreerrors": True,
        }

        try:
            with YoutubeDL(ydl_opts) as ydl:
                channel_info = ydl.extract_info(
                    channel_url,
                    download=False
                )

            videos = channel_info.get("entries", [])

            if not videos:
                return "No videos found on the YouTube channel."

            topic_words = set(topic.lower().split())

            matching_videos = []

            for video in videos:
                if not video:
                    continue

                title = video.get("title", "")
                title_words = set(title.lower().split())

                score = len(topic_words.intersection(title_words))

                if score > 0:
                    matching_videos.append((score, video))

            matching_videos.sort(
                key=lambda item: item[0],
                reverse=True
            )

            if not matching_videos:
                return f"No relevant videos found for topic: {topic}"

            results = []

            transcript_api = YouTubeTranscriptApi()

            for score, video in matching_videos[:3]:

                video_id = video.get("id")
                title = video.get("title", "Untitled")

                if not video_id:
                    continue

                try:
                    transcript = transcript_api.fetch(
                        video_id,
                        languages=["en", "hi"]
                    )

                    transcript_text = " ".join(
                        snippet.text for snippet in transcript
                    )

                    results.append(
                        f"\nVideo Title: {title}\n"
                        f"Video URL: https://www.youtube.com/watch?v={video_id}\n"
                        f"Transcript:\n{transcript_text}\n"
                    )

                except Exception as e:
                    results.append(
                        f"\nVideo Title: {title}\n"
                        f"Video ID: {video_id}\n"
                        f"Transcript unavailable: {str(e)}\n"
                    )

            return "\n".join(results)

        except Exception as e:
            return f"YouTube search error: {str(e)}"


yt_tool = YoutubeChannelSearchTool()