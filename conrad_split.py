import os
import re

def split_conrad_book(input_filename):
    # Regular expressions to detect Parts and Chapters
    # The regex ignores leading/trailing whitespaces and matches the typical Gutenberg formatting
    part_pattern = re.compile(r'^\s*PART\s+(I|II)--', re.IGNORECASE)
    chapter_pattern = re.compile(r'^\s*CHAPTER\s+[A-Z]+--', re.IGNORECASE)

    current_part = 0
    current_chapter = 0
    chapter_lines = []

    # Helper function to save the current chapter's content to the correct directory
    def save_current_chapter():
        if current_part > 0 and current_chapter > 0 and chapter_lines:
            # Create the directory structure (e.g., data1/part1)
            dir_path = os.path.join("datag", f"part{current_part}")
            os.makedirs(dir_path, exist_ok=True)
            
            # Save the file (e.g., data1/part1/chapter1.txt)
            file_path = os.path.join(dir_path, f"chapter{current_chapter}.txt")
            with open(file_path, 'w', encoding='utf-8') as out_f:
                out_f.writelines(chapter_lines)
            
            print(f"Saved: {file_path}")

    # Read the text file line by line
    with open(input_filename, 'r', encoding='utf-8') as f:
        for line in f:
            # Check if the line is a "PART" heading
            part_match = part_pattern.match(line)
            if part_match:
                save_current_chapter()  # Save the previous chapter before switching parts
                chapter_lines = []      # Clear the buffer
                
                # Assign part number based on the roman numeral
                part_num_str = part_match.group(1).upper()
                if part_num_str == 'I':
                    current_part = 1
                elif part_num_str == 'II':
                    current_part = 2
                    
                current_chapter = 0     # Reset chapter count for the new part
                continue
            
            # Check if the line is a "CHAPTER" heading
            if chapter_pattern.match(line):
                save_current_chapter()  # Save the previous chapter
                
                current_chapter += 1
                chapter_lines = [line]  # Start the new chapter with the chapter title
                continue
            
            # If we are currently inside a chapter, collect its text
            if current_chapter > 0:
                chapter_lines.append(line)
        
        # Save the very last chapter when the loop finishes
        save_current_chapter()

if __name__ == "__main__":
    # Ensure 'conrad_chance.txt' is in the same directory as the script
    split_conrad_book("conrad_chance.txt")
