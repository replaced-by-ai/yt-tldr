# YouTube Email Summarizer

This project is a Python application that monitors a list of YouTube channels for new videos, generates a summary of the video's transcript, and sends the summary in an email.

## Features

- Monitors multiple YouTube channels for new video uploads.
- Fetches video transcripts using `youtube-transcript-api`.
- Generates concise summaries of transcripts using the OpenAI API.
- Sends email notifications with the video summary.
- Uses a local SQLite database to track processed videos and avoid duplicates.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd youtube-email-summary
    ```

2.  **Install dependencies:**
    It is recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

## Configuration

This project requires several environment variables to be set. Create a `.env` file in the root of the project directory and add the following variables:

```
# YouTube Data API Key
YOUTUBE_API_KEY="YOUR_YOUTUBE_API_KEY"

# OpenAI API Key
OPENAI_API_KEY="YOUR_OPENAI_API_KEY"

# Email configuration
SMTP_SERVER="smtp.example.com"
SMTP_PORT=587
SMTP_USERNAME="your_email@example.com"
SMTP_PASSWORD="your_email_password"
SENDER_EMAIL="your_email@example.com"
RECIPIENT_EMAIL="recipient_email@example.com"

# YouTube Channel IDs to monitor (comma-separated)
YOUTUBE_CHANNEL_IDS="UC-lHJZR3Gqxm24_Vd_AJ5Yw,UC8butISFwT-Wl7EV0hUK0BQ"
```

**Note:** Due to limitations in some environments, loading variables from a `.env` file might not work. In that case, you will need to set these environment variables manually in your shell:
```bash
export YOUTUBE_API_KEY="YOUR_YOUTUBE_API_KEY"
export OPENAI_API_KEY="YOUR_OPENAI_API_KEY"
# etc.
```

### Required Environment Variables

- `YOUTUBE_API_KEY`: Your API key for the YouTube Data API.
- `OPENAI_API_KEY`: Your API key for the OpenAI API.
- `YOUTUBE_CHANNEL_IDS`: A comma-separated list of YouTube channel IDs to monitor.
- `SMTP_SERVER`: The address of your SMTP server.
- `SMTP_PORT`: The port of your SMTP server.
- `SMTP_USERNAME`: Your username for the SMTP server.
- `SMTP_PASSWORD`: Your password for the SMTP server.
- `SENDER_EMAIL`: The email address to send the summary from.
- `RECIPIENT_EMAIL`: The email address to send the summary to.

## Usage

To run the application, execute the `main.py` script from the `src` directory:

```bash
python src/main.py
```

The script will check for new videos, process them, and send emails with the summaries. It can be scheduled to run periodically using a cron job or a similar task scheduler.

## Troubleshooting

### Transcript Fetching Issues

The `youtube-transcript-api` library may be blocked by YouTube when run from cloud providers or data centers. If you encounter errors related to fetching transcripts, you may need to configure a proxy. Please refer to the [youtube-transcript-api documentation](https://github.com/jdepoix/youtube-transcript-api#working-around-ip-bans-requestblocked-or-ipblocked-exception) for more information on how to use proxies.
