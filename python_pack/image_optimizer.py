import argparse
from PIL import Image
import os

def optimize_image(input_path, output_path, quality=85):
    try:
        picture = Image.open(input_path)
        picture.save(output_path, "JPEG", optimize=True, quality=quality)
        print(f"Optimized {input_path} -> {output_path} (Quality: {quality})")
    except Exception as e:
        print(f"Error optimizing {input_path}: {e}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Optimize and compress JPEG images.')
    parser.add_argument('input', type=str, help='Input image path')
    parser.add_argument('output', type=str, help='Output image path')
    parser.add_argument('--quality', type=int, default=85, help='Quality 1-100 (default: 85)')
    args = parser.parse_args()
    optimize_image(args.input, args.output, args.quality)
