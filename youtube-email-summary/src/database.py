import sqlite3
import os

DB_FILE = "processed_videos.db"

def create_database():
    """
    Creates the SQLite database and the 'videos' table if they don't exist.
    """
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS videos (
            video_id TEXT PRIMARY KEY
        )
    """)
    conn.commit()
    conn.close()

def add_video(video_id):
    """
    Adds a video ID to the database.

    Args:
        video_id: The ID of the video to add.
    """
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO videos (video_id) VALUES (?)", (video_id,))
        conn.commit()
    except sqlite3.IntegrityError:
        # The video ID is already in the database
        pass
    conn.close()

def is_video_processed(video_id):
    """
    Checks if a video has already been processed.

    Args:
        video_id: The ID of the video to check.

    Returns:
        True if the video has been processed, False otherwise.
    """
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT video_id FROM videos WHERE video_id = ?", (video_id,))
    result = cursor.fetchone()
    conn.close()
    return result is not None

if __name__ == '__main__':
    # Test the database functions
    create_database()
    print("Database created.")

    test_video_id_1 = "video1"
    test_video_id_2 = "video2"

    print(f"Is {test_video_id_1} processed? {is_video_processed(test_video_id_1)}")
    add_video(test_video_id_1)
    print(f"Adding {test_video_id_1} to the database.")
    print(f"Is {test_video_id_1} processed? {is_video_processed(test_video_id_1)}")
    print(f"Is {test_video_id_2} processed? {is_video_processed(test_video_id_2)}")

    # Clean up the test database
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
        print("Test database cleaned up.")
