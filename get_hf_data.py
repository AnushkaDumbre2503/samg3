# ============================================
# Script Name: get_hf_data.py
# Purpose: Download RSICD dataset via Hugging Face
# and save sample agricultural images to disk.
# ============================================
import os
from datasets import load_dataset

# --- Configuration ---
# Define where to save the extracted JPEGs
OUTPUT_FOLDER = "images"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("--- Starting Hugging Face Data Fetcher ---")
print("NOTE: The first run will take time to download dataset metadata.")
print("Attempting to load 'arampacha/rsicd' dataset (train split)...")

try:
    # This loads the dataset information without downloading all images instantly
    dataset = load_dataset("arampacha/rsicd", split="train")
    print("Dataset connection successful!")
    print(f"Total images available in training set: {len(dataset)}")

    print(f"\nSearching for agricultural images to save into '{OUTPUT_FOLDER}'...")
    saved_count = 0
    samples_to_save = 5 # How many images you want
    search_depth = 300  # How many images to scan through

    # Iterate through the dataset looking for keywords
    for i in range(search_depth):
        if saved_count >= samples_to_save:
            break
        
        item = dataset[i]
        # Combine all captions into one lowercase string for easy searching
        caption_text = " ".join(item['captions']).lower()
        
        # Keywords to identify agricultural land
        search_terms = ["farm", "field", "agriculture", "meadow", "crop"]
        
        if any(term in caption_text for term in search_terms):
            # We found a match!
            image_obj = item['image']
            # Create a filename based on its index number
            filename = f"rsicd_hf_sample_{i}.jpg"
            filepath = os.path.join(OUTPUT_FOLDER, filename)
            
            # Save the image object as a physical JPEG file
            image_obj.save(filepath, "JPEG")
            print(f"[Saved {saved_count+1}/{samples_to_save}] : {filename} (Found via caption match)")
            saved_count += 1
            
    print(f"\n--- Finished ---")
    print(f"Successfully saved {saved_count} agricultural images to the '{OUTPUT_FOLDER}' directory.")

except Exception as e:
    print("\nAn error occurred during the download process:")
    print(e)
    print("Please ensure you have internet access.")