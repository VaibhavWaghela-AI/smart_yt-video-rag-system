import os
import json

# --- Configuration ---
input_folder = "chunks"  # The folder with your current small chunks
output_folder = "chunks_merged" # A new folder for the properly-sized chunks
max_words_per_chunk = 150 # The target size for your new chunks
# --------------------

os.makedirs(output_folder, exist_ok=True)

def merge_chunks_by_sentence(segments, max_words):
    """Merges small Whisper segments into larger, semantically complete chunks."""
    merged_chunks = []
    current_chunk_text = ""
    current_chunk_start = 0.0
    
    if not segments:
        return []

    for i, segment in enumerate(segments):
        if not current_chunk_text:
            current_chunk_start = segment['start']

        current_chunk_text += segment['text'] + " "
        
        ends_with_punctuation = segment['text'].strip().endswith(('.', '?', '!'))
        word_count = len(current_chunk_text.split())

        if (word_count >= max_words and ends_with_punctuation) or (i == len(segments) - 1):
            merged_chunks.append({
                "start": current_chunk_start,
                "end": segment['end'],
                "text": current_chunk_text.strip()
            })
            current_chunk_text = ""
            
    return merged_chunks

print(f"--- Starting to merge chunks from '{input_folder}' to '{output_folder}' ---")
json_files = sorted(os.listdir(input_folder))

for json_file in json_files:
    if json_file.endswith(".json"):
        input_path = os.path.join(input_folder, json_file)
        output_path = os.path.join(output_folder, json_file)
        
        with open(input_path, "r", encoding="utf-8") as f:
            small_chunks = json.load(f)
        
        larger_chunks = merge_chunks_by_sentence(small_chunks, max_words=max_words_per_chunk)
        
        # Add the number and title to the new larger chunks
        for chunk in larger_chunks:
            chunk['number'] = small_chunks[0]['number']
            chunk['title'] = small_chunks[0]['title']

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(larger_chunks, f, ensure_ascii=False, indent=4)
        
        print(f"Processed {json_file}: Converted {len(small_chunks)} small chunks into {len(larger_chunks)} merged chunks.")

print("\n--- Merging complete! ---")