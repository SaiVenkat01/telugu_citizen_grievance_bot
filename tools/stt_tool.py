import whisper
import os

# Load model once when the tool is initialized
# 'base' is good for speed; use 'small' or 'medium' for better Telugu accuracy
model_stt = whisper.load_model("base") 

def speech_to_text(audio_path: str):
    if not os.path.exists(audio_path):
        return "Error: File not found"
    
    # Transcribe specifically for Telugu
    result = model_stt.transcribe(audio_path, language="te")
    return result["text"]