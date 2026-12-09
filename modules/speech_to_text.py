from faster_whisper import WhisperModel


class SpeechToText:
    """
    Handles lecture audio/video transcription
    using faster-whisper.
    """

    def __init__(
        self,
        model_size="base",
        device="cpu",
        compute_type="int8"
    ):
        self.model_size = model_size
        self.device = device
        self.compute_type = compute_type

        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type
        )

    def transcribe(self, file_path):
        """
        Transcribe an audio/video file.

        Returns:
            transcript: Complete transcript text
            segments: List containing timestamped segments
        """

        segments, info = self.model.transcribe(
            file_path,
            beam_size=5
        )

        transcript_parts = []
        transcript_segments = []

        for segment in segments:

            text = segment.text.strip()

            if text:

                transcript_parts.append(text)

                transcript_segments.append(
                    {
                        "start": segment.start,
                        "end": segment.end,
                        "text": text
                    }
                )

        transcript = " ".join(transcript_parts)

        return transcript, transcript_segments