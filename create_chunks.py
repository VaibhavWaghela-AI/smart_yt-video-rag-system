import whisper
import json
import os
import torch

# --- Configuration ---
model_name = "medium"
input_folder = "audios"
output_folder = "chunks"
# --------------------

# --- GPU Check ---
if torch.cuda.is_available():
    print(f" GPU found: {torch.cuda.get_device_name(0)}")
    device = "cuda"
else:
    print(" WARNING: No GPU found. The script will run on the CPU.")
    device = "cpu"
# --------------------

os.makedirs(output_folder, exist_ok=True)

print(f"\nLoading Whisper model: {model_name}...")
model = whisper.load_model(model_name, device=device)
print("Model loaded.")

audios = sorted(os.listdir(input_folder))
print(f"Found {len(audios)} total files to process.")

# Loop through each audio file one by one
for i, audio_file in enumerate(audios):
    print(f"\n--- Processing file {i+1}/{len(audios)}: {audio_file} ---")
    
    # Define the expected output path
    output_path = os.path.join(output_folder, f"{audio_file}.json")
    
    # This check makes the script restart-proof
    if os.path.exists(output_path):
        print("  -> Result already exists. Skipping.")
        continue
        
    try:
        # We call model.transcribe for each file individually
        result = model.transcribe(audio=os.path.join(input_folder, audio_file), language="hi", task="translate")
        
        # Now we know for sure the 'result' will be a correctly formatted dictionary
        if "segments" in result and isinstance(result["segments"], list):
            number = audio_file.split("-")[0].strip()
            title = audio_file.split("-")[1][:-4].strip()

            chunks = []
            for segment in result["segments"]:
                chunks.append({
                    "number": number,
                    "title": title,
                    "start": segment["start"],
                    "end": segment["end"],
                    "text": segment["text"]
                })
            
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(chunks, f, ensure_ascii=False, indent=4)
            print(f"  -> Successfully saved chunks to {output_path}")
        else:
            print(f"  -> WARNING: No segments found for {audio_file}. It might be silent. Skipping.")
            
    except Exception as e:
        print(f"  ->  UNEXPECTED ERROR processing {audio_file}: {e}")

print("\n--- All Files Processed ---")