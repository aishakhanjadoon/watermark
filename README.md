# Image Watermarker

A simple Python script that adds a text watermark to `.jpg`, `.jpeg`, and `.png` images (You can add more types in the script) in a folder and saves the new images to an output folder. It works on different image sizes too.

## What You Need to Set Up

Since this repo only includes `main.py` and `README.md` and a `font.tff`, set up the rest in the same folder as `main.py`:

1. Create a folder named `input_dir` and put the images you want to watermark inside it.
2. OPTIONAL: Use your own `.ttf` file and update the filename in `main.py` if you want a different font.
3. Install Pillow:
   ```bash
   pip install pillow
   ```

*(Optional: create and activate a virtual environment first with `python3 -m venv venv` and `source venv/bin/activate` on Linux/macOS, or `venv\Scripts\activate` on Windows.)*

## How to Run

1. Open `main.py` and change `"WaterMarkText"` to whatever watermark text you want.
2. Run the script:
   ```bash
   python3 main.py
   ```
3. The script will create `output_dir` automatically and save your watermarked images there as `Watermarked_<filename>`.

## Expected Folder Layout

```text
your-folder/
├── main.py
├── README.md
├── FontOfYourChoice/Default.ttf
├── input_dir/
└── output_dir/   (created automatically)
```
