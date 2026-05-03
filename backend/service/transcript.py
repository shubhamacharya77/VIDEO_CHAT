from faster_whisper import WhisperModel

class Transcript():
    def __init__(self):
        self.model = WhisperModel(
            "base",
            compute_type="int8"    # faster on CPU
        )
    def script_model(self,file_path):
        segments, info = self.model.transcribe(file_path,chunk_length=30)
        return segments