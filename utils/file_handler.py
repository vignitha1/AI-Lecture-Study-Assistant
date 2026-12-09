from pathlib import Path
import uuid

from mutagen import File


ALLOWED_EXTENSIONS = {
    ".mp3",
    ".wav",
    ".m4a",
    ".mp4"
}

MAX_FILE_SIZE_MB = 500
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024


def validate_file(uploaded_file):
    """
    Validate the uploaded lecture file.

    Returns:
        tuple: (is_valid, error_message)
    """

    if uploaded_file is None:
        return False, "No file was uploaded."

    file_name = uploaded_file.name

    extension = Path(
        file_name
    ).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:

        allowed = ", ".join(
            sorted(ALLOWED_EXTENSIONS)
        )

        return (
            False,
            f"Unsupported file type. Allowed: {allowed}"
        )

    file_size = uploaded_file.size

    if file_size == 0:
        return False, "The uploaded file is empty."

    if file_size > MAX_FILE_SIZE_BYTES:

        return (
            False,
            f"File is too large. Maximum size is "
            f"{MAX_FILE_SIZE_MB} MB."
        )

    return True, ""


def save_uploaded_file(
    uploaded_file,
    upload_directory="data/uploads"
):
    """
    Save an uploaded lecture file using
    a unique filename.

    Returns:
        str: Path of the saved file.
    """

    upload_path = Path(
        upload_directory
    )

    upload_path.mkdir(
        parents=True,
        exist_ok=True
    )

    extension = Path(
        uploaded_file.name
    ).suffix.lower()

    unique_name = (
        f"{uuid.uuid4().hex}{extension}"
    )

    file_path = upload_path / unique_name

    with open(file_path, "wb") as file:
        file.write(
            uploaded_file.getbuffer()
        )

    return str(file_path)


def save_transcript(
    transcript,
    original_filename,
    transcript_directory="data/transcripts"
):
    """
    Save the generated transcript as a TXT file.

    Returns:
        str: Path of the transcript file.
    """

    transcript_path = Path(
        transcript_directory
    )

    transcript_path.mkdir(
        parents=True,
        exist_ok=True
    )

    original_name = Path(
        original_filename
    ).stem

    unique_name = (
        f"{original_name}_transcript_"
        f"{uuid.uuid4().hex[:8]}.txt"
    )

    file_path = (
        transcript_path / unique_name
    )

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(transcript)

    return str(file_path)


def get_media_duration(file_path):
    """
    Get duration of an audio/video file.

    Returns:
        float: Duration in seconds.
        None: If duration cannot be determined.
    """

    try:

        media = File(file_path)

        if (
            media is not None
            and media.info is not None
        ):
            return float(
                media.info.length
            )

    except Exception:
        pass

    return None


def format_duration(duration_seconds):
    """
    Convert seconds into MM:SS or HH:MM:SS.
    """

    if duration_seconds is None:
        return "Unknown"

    total_seconds = int(
        duration_seconds
    )

    hours, remainder = divmod(
        total_seconds,
        3600
    )

    minutes, seconds = divmod(
        remainder,
        60
    )

    if hours > 0:

        return (
            f"{hours:02d}:"
            f"{minutes:02d}:"
            f"{seconds:02d}"
        )

    return (
        f"{minutes:02d}:"
        f"{seconds:02d}"
    )


def format_file_size(size_bytes):
    """
    Convert bytes into a readable file size.
    """

    if size_bytes < 1024:
        return f"{size_bytes} B"

    if size_bytes < 1024 * 1024:

        return (
            f"{size_bytes / 1024:.2f} KB"
        )

    return (
        f"{size_bytes / (1024 * 1024):.2f} MB"
    )


def format_timestamp(seconds):
    """
    Convert seconds into HH:MM:SS format.
    """

    if seconds is None:
        return "00:00:00"

    total_seconds = int(seconds)

    hours, remainder = divmod(
        total_seconds,
        3600
    )

    minutes, seconds = divmod(
        remainder,
        60
    )

    return (
        f"{hours:02d}:"
        f"{minutes:02d}:"
        f"{seconds:02d}"
    )