import os
from PIL import Image
import argparse

def compress_jpg(input_path, output_path, quality=75):
    """
    Compress a JPG image by reducing its quality to save storage space.
    
    :param input_path: Path to the input JPG file.
    :param output_path: Path to save the compressed JPG file.
    :param quality: Quality level (0-100), lower means more compression but lower quality.
    """
    try:
        # Open the image
        with Image.open(input_path) as img:
            # Ensure it's RGB mode for JPG
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Save with compression
            img.save(output_path, 'JPEG', quality=quality, optimize=True)
        
        original_size = os.path.getsize(input_path) / 1024  # in KB
        compressed_size = os.path.getsize(output_path) / 1024  # in KB
        print(f"Original size: {original_size:.2f} KB")
        print(f"Compressed size: {compressed_size:.2f} KB")
        print(f"Space saved: {original_size - compressed_size:.2f} KB ({((original_size - compressed_size) / original_size * 100):.2f}%)")
    
    except Exception as e:
        print(f"Error compressing image: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compress JPG images to reduce storage space.")
    parser.add_argument("input", help="Path to the input JPG file.")
    parser.add_argument("output", help="Path to save the compressed JPG file.")
    parser.add_argument("-q", "--quality", type=int, default=75, help="Quality level (0-100), default is 75.")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"Input file does not exist: {args.input}")
    else:
        compress_jpg(args.input, args.output, args.quality)
