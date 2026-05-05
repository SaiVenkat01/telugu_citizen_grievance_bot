import whisper
import ollama
import fastapi
import torch

print("Whisper version:", whisper.__version__)
print("CUDA Available (GPU):", torch.cuda.is_available())
print("All libraries loaded successfully!")