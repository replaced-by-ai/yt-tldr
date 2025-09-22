import os
from openai import OpenAI

def summarize_transcript(api_key, transcript):
    """
    Summarizes a transcript using the OpenAI API.

    Args:
        api_key: The OpenAI API key.
        transcript: The transcript to summarize.

    Returns:
        The summary of the transcript, or None if an error occurs.
    """
    if not api_key:
        raise ValueError("API key is required.")

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes YouTube video transcripts."},
                {"role": "user", "content": f"Please summarize the following transcript:\n\n{transcript}"}
            ]
        )
        summary = response.choices[0].message.content
        return summary
    except Exception as e:
        print(f"An error occurred while summarizing the transcript: {e}")
        return None

if __name__ == '__main__':
    # The user needs to set the OPENAI_API_KEY environment variable manually.
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        sample_transcript = """
        This is a sample transcript of a very long and boring video.
        It talks about many things, but none of them are very interesting.
        The speaker has a monotonous voice and the video is poorly lit.
        I am writing this transcript to test the summarizer.
        The summarizer should be able to take this long and boring text
        and produce a short and concise summary.
        I hope it works.
        """
        summary = summarize_transcript(api_key, sample_transcript)
        if summary:
            print("Summary:")
            print(summary)
        else:
            print("Could not generate summary.")
    else:
        print("OPENAI_API_KEY environment variable not set.")
        print("Please set it to your OpenAI API key.")
