import os
import googleapiclient.discovery

# I am having trouble creating the .env file, so I will proceed without it for now.
# The user will need to manually provide the API key.

def get_latest_videos(api_key, channel_ids):
    """
    Gets the latest videos from a list of YouTube channels.

    Args:
        api_key: The YouTube Data API key.
        channel_ids: A list of YouTube channel IDs.

    Returns:
        A list of video IDs for the latest videos.
    """
    if not api_key:
        raise ValueError("API key is required.")

    youtube = googleapiclient.discovery.build("youtube", "v3", developerKey=api_key)

    video_ids = []
    for channel_id in channel_ids:
        # Get the uploads playlist ID for the channel
        request = youtube.channels().list(
            part="contentDetails",
            id=channel_id
        )
        response = request.execute()

        if "items" not in response or not response["items"]:
            print(f"Could not find channel with ID {channel_id}")
            continue

        uploads_playlist_id = response["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]

        # Get the latest videos from the uploads playlist
        request = youtube.playlistItems().list(
            part="snippet",
            playlistId=uploads_playlist_id,
            maxResults=5  # Get the 5 latest videos
        )
        response = request.execute()

        for item in response["items"]:
            video_ids.append(item["snippet"]["resourceId"]["videoId"])

    return video_ids

if __name__ == '__main__':
    # The user needs to set the YOUTUBE_API_KEY environment variable manually.
    api_key = os.getenv("YOUTUBE_API_KEY")
    if api_key:
        channel_ids = ["UC-lHJZR3Gqxm24_Vd_AJ5Yw", "UC8butISFwT-Wl7EV0hUK0BQ"]
        try:
            latest_videos = get_latest_videos(api_key, channel_ids)
            print("Latest videos:")
            for video_id in latest_videos:
                print(f"  - https://www.youtube.com/watch?v={video_id}")
        except Exception as e:
            print(f"An error occurred: {e}")
    else:
        print("YOUTUBE_API_KEY environment variable not set.")
        print("Please set it to your YouTube Data API key.")
