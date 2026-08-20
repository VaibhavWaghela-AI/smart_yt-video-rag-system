import os
import time

# --- IMPORTANT: EDIT THIS LINE ---
folder_path = r"C:\Users\VAIBHAV WAGHELA\Desktop\RAG PROJECT\audios"

# --- Safety Feature: Dry Run ---
# Set to True to see proposed changes without renaming anything.
# Set to False to perform the final renaming.
dry_run = False

# --- SCRIPT START ---
print("--- Numbering Script Started ---")

abs_folder_path = os.path.abspath(folder_path)
print(f"Working in absolute path: '{abs_folder_path}'\n")

if dry_run:
    print("--- RUNNING IN DRY RUN MODE ---\n")
else:
    print("--- RUNNING IN LIVE MODE ---\n")

try:
    all_files = sorted(os.listdir(abs_folder_path))
except FileNotFoundError:
    print(f"ERROR: The folder '{abs_folder_path}' was not found.")
    exit()

# Initialize a counter for numbering the files
file_counter = 1

# Loop through each file
for filename in all_files:
    # Check for any .mp3 file (case-insensitive)
    if filename.strip().lower().endswith(".mp3"):
        
        # This is the original title without the .mp3 extension
        base_title = filename[:-4]

        # Construct the final numbered filename
        new_filename = f"{file_counter:02d} - {base_title}.mp3"
        
        old_path = os.path.join(abs_folder_path, filename)
        new_path = os.path.join(abs_folder_path, new_filename)
        
        print(f"-> Found: '{filename}'")
        print(f"   Proposing: '{new_filename}'")
        
        if not dry_run:
            try:
                os.rename(old_path, new_path)
                print("   Rename command executed.")
                
                # Verification Step
                time.sleep(0.1)
                if os.path.exists(new_path):
                    print("VERIFIED: New file exists!")
                else:
                    print("    CRITICAL ERROR: New file does not exist after renaming!")
            except OSError as e:
                print(f"   ->  ERROR: Could not rename. Reason: {e}")
        
        # Increment the counter for the next mp3 file
        file_counter += 1

print("\n--- Script Finished ---")