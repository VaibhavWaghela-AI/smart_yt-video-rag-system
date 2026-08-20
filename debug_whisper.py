import whisper
import os
import torch
from pprint import pprint # Use pprint for a more readable output

# --- Configuration ---
model_name = "large-v2"
input_folder = "audios"

# !!! EDIT THIS LINE !!!
# Put the name of ONE of your audio files here
file_to_test = "test_clip_10s.mp3"
# !!!!!!!!!!!!!!!!!!!!

# --- GPU Check ---
if torch.cuda.is_available():
    print(f"GPU found: {torch.cuda.get_device_name(0)}")
    device = "cuda"
else:
    print("WARNING: No GPU found. The script will run on the CPU.")
    device = "cpu"
# --------------------

# Load the model
print(f"\nLoading Whisper model: {model_name}...")
model = whisper.load_model(model_name, device=device)
print("Model loaded.")

# Define the full path to the audio file
audio_path = os.path.join(input_folder, file_to_test)

if not os.path.exists(audio_path):
    print(f"\n---  ERROR: The test file was not found! ---")
    print(f"Please make sure the file '{file_to_test}' exists inside the '{input_folder}' folder.")
else:
    try:
        print(f"\n--- Transcribing '{file_to_test}' ---")
        result = model.transcribe(audio=audio_path, language="hi", task="translate")

        print("\n---  Transcription Complete! ---")
        print("--- Here is the result object: ---\n")

        # Print the type of the result (is it a dictionary, a string, etc.?)
        print(f"Type of result: {type(result)}\n")
        
        # Print the full result object in a readable format
        pprint(result)

    except Exception as e:
        print(f"\n---  An error occurred during transcription ---")
        print(e)