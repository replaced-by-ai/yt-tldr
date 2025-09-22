import os
from youtube_monitor import get_latest_videos
from transcript_fetcher import get_transcript
from summarizer import summarize_transcript
from email_sender import send_email
from database import create_database, add_video, is_video_processed

def main():
    """
    The main function of the YouTube Email Summarizer.
    """
    # Set up the database
    create_database()

    # Load configuration from environment variables
    youtube_api_key = os.getenv("YOUTUBE_API_KEY")
    openai_api_key = os.getenv("OPENAI_API_KEY")
    youtube_channel_ids_str = os.getenv("YOUTUBE_CHANNEL_IDS")

    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port_str = os.getenv("SMTP_PORT")
    smtp_username = os.getenv("SMTP_USERNAME")
    smtp_password = os.getenv("SMTP_PASSWORD")
    sender_email = os.getenv("SENDER_EMAIL")
    recipient_email = os.getenv("RECIPIENT_EMAIL")

    # Validate required environment variables
    required_vars = {
        "YOUTUBE_API_KEY": youtube_api_key,
        "OPENAI_API_KEY": openai_api_key,
        "YOUTUBE_CHANNEL_IDS": youtube_channel_ids_str,
        "SMTP_SERVER": smtp_server,
        "SMTP_PORT": smtp_port_str,
        "SMTP_USERNAME": smtp_username,
        "SMTP_PASSWORD": smtp_password,
        "SENDER_EMAIL": sender_email,
        "RECIPIENT_EMAIL": recipient_email,
    }

    missing_vars = [key for key, value in required_vars.items() if not value]
    if missing_vars:
        print("The following environment variables are not set:", ", ".join(missing_vars))
        return

    # Parse channel IDs and SMTP port
    youtube_channel_ids = youtube_channel_ids_str.split(',')
    try:
        smtp_port = int(smtp_port_str)
    except ValueError:
        print("SMTP_PORT must be an integer.")
        return

    print("Checking for new videos...")
    latest_videos = get_latest_videos(youtube_api_key, youtube_channel_ids)

    if not latest_videos:
        print("No new videos found.")
        return

    for video_id in latest_videos:
        print(f"Processing video: https://www.youtube.com/watch?v={video_id}")

        if is_video_processed(video_id):
            print("  - Video already processed. Skipping.")
            continue

        transcript = get_transcript(video_id)
        if not transcript:
            print(f"  - Could not get transcript. Skipping.")
            continue

        summary = summarize_transcript(openai_api_key, transcript)
        if not summary:
            print(f"  - Could not generate summary. Skipping.")
            continue

        print("  - Summary generated. Sending email...")
        subject = f"New YouTube Video Summary: {video_id}"
        body = f"A new video has been uploaded:\n\nhttps://www.youtube.com/watch?v={video_id}\n\nSummary:\n{summary}"

        email_sent = send_email(
            subject=subject,
            body=body,
            sender_email=sender_email,
            recipient_email=recipient_email,
            smtp_server=smtp_server,
            smtp_port=smtp_port,
            smtp_username=smtp_username,
            smtp_password=smtp_password
        )

        if email_sent:
            print("  - Email sent successfully.")
            add_video(video_id)
            print(f"  - Video {video_id} added to the database.")
        else:
            print("  - Failed to send email.")

if __name__ == "__main__":
    main()
