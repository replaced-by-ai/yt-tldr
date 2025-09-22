from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound

def get_transcript(video_id):
    """
    Gets the transcript for a YouTube video.

    Args:
        video_id: The ID of the YouTube video.

    Returns:
        The transcript of the video as a single string, or None if the transcript
        is not available.
    """
    # NOTE: This function may fail in some environments due to YouTube blocking
    # requests from cloud providers. If this happens, you may need to use a proxy.
    # See the youtube-transcript-api documentation for more information.
    try:
        ytt_api = YouTubeTranscriptApi()
        transcript_list = ytt_api.list(video_id)

        # Try to find a manually created English transcript
        try:
            transcript = transcript_list.find_manually_created_transcript(['en'])
        except NoTranscriptFound:
            # If not found, try to find an auto-generated English transcript
            try:
                transcript = transcript_list.find_generated_transcript(['en'])
            except NoTranscriptFound:
                # If no English transcript is found, get the first one in the list
                transcript = transcript_list[0]

        transcript_data = transcript.fetch()
        transcript_text = " ".join([item['text'] for item in transcript_data])
        return transcript_text
    except TranscriptsDisabled:
        print(f"Transcripts are disabled for video {video_id}")
        return None
    except Exception as e:
        print(f"Could not get transcript for video {video_id}: {e}")
        return None

if __name__ == '__main__':
    # Example video ID. This video has a transcript.
    # Video: "What is a Large Language Model (LLM)?" by Google for Developers
    test_video_id = "zizonUhCEss"

    transcript = get_transcript(test_video_id)
    if transcript:
        print(f"Transcript for video {test_video_id}:")
        print(transcript[:500] + "...")
    else:
        print(f"Could not retrieve transcript for video {test_video_id}.")
