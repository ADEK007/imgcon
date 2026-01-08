import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
from pillow_heif import register_heif_opener

# Initialize the HEIF decoder
register_heif_opener()


def select_and_convert():
    # 1. Create a hidden Tkinter root window to use the file dialog
    root = tk.Tk()
    root.withdraw()

    # 2. Ask the user to select the folder
    folder_selected = filedialog.askdirectory(
        title="Select Folder containing HEIC files")

    if not folder_selected:
        print("No folder selected. Exiting.")
        return

    # 3. Create the output folder
    output_folder = os.path.join(folder_selected, "Converted_PNGs")
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # 4. Process the files
    files = [f for f in os.listdir(
        folder_selected) if f.lower().endswith(".heic")]

    if not files:
        messagebox.showinfo(
            "No Files", "No .heic files found in the selected folder.")
        return

    count = 0
    for filename in files:
        try:
            # Open HEIC
            img_path = os.path.join(folder_selected, filename)
            image = Image.open(img_path)

            # Prepare PNG name
            base_name = os.path.splitext(filename)[0]
            output_path = os.path.join(output_folder, f"{base_name}.png")

            # Save as PNG
            image.save(output_path, "PNG")
            count += 1
            print(f"Converted: {filename}")
        except Exception as e:
            print(f"Error converting {filename}: {e}")

    messagebox.showinfo(
        "Success", f"Conversion complete!\n{count} files saved to:\n{output_folder}")


if __name__ == "__main__":
    select_and_convert()
