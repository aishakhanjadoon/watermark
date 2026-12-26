from PIL import ImageFont, ImageDraw, Image
from pathlib import Path
from math import sqrt

BASE_DIR = Path(__file__).resolve().parent

def water_marker(input_dir, output_dir, watermark, font_size = 30):
    output_path = Path(output_dir)
    input_path = Path(input_dir)
    #create dir if doesnt exist
    output_path.mkdir(parents=True, exist_ok=True)
    font_path  = Path(__file__).with_name("SuperMaples-2vR2w.ttf")
    
    #get images
    for entry in input_path.iterdir():
        if entry.is_file() and entry.suffix.lower() in {".jpeg",".jpg",".png"}:
            #open the image
            
            with Image.open(entry) as original:
                width, height = original.size
                print(f"Width: {width}, Height: {height}")
                total_pixels = width * height
                
                
                
                font_size = max(16, int(sqrt(total_pixels) * 0.04))
                font = ImageFont.truetype(str(font_path), size=font_size)
                #make a canvas
                draw = ImageDraw.Draw(original)
                #get text dimensions
                left,top,right,bottom = draw.textbbox((0,0),watermark,font=font)
                text_width = right - left
                text_height = bottom - top
                print(f"Height of text: {text_height}, Width of text: {text_width}")
                
                margin = max(12, int(min(width, height) * 0.05))
                x = max(0, width - text_width - margin - left)
                y = max(0, height - text_height - margin - top)
                
                draw.text((x,y), fill="white", font= font, text=watermark)
                
                output_file = output_path/f"Watermarked_{entry.name}"
                original.save(output_file)
                print(f"Image saved as {output_file}")
                     
                
                
if __name__ == "__main__" :
    output_dir = BASE_DIR/"output_dir"   
    input_dir = BASE_DIR/"input_dir"       
    water_marker(input_dir, output_dir, "waterMarkText")
