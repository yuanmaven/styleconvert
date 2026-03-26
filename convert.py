#!/usr/bin/env python3
"""Convert portrait photos to blue ink pen illustration style using Gemini."""

import os
import sys
import time
import base64
from pathlib import Path
from google import genai
from google.genai import types

API_KEY = os.environ.get("GEMINI_API_KEY", "")
if not API_KEY:
    print("Error: GEMINI_API_KEY not set")
    sys.exit(1)

client = genai.Client(api_key=API_KEY)

PROMPT = """Convert this portrait photo into a blue ballpoint pen ink illustration.
Style requirements:
- Blue ink pen lines only (like a ballpoint pen sketch)
- Detailed cross-hatching and line work for shading
- Clean, confident outlines for the face and features
- Hair should have flowing pen strokes showing texture
- The illustration should capture the person's likeness and expression
- Output on a pure white background with NO other background elements
- Only show the person from roughly chest/shoulders up
- The style should look hand-drawn by a skilled illustrator using a single blue pen
"""

def convert_image(input_path: Path, output_path: Path):
    """Convert a single portrait image."""
    print(f"  Processing: {input_path.name}")

    # Read and encode image
    image_bytes = input_path.read_bytes()

    # Determine mime type
    suffix = input_path.suffix.lower()
    mime_map = {'.jpeg': 'image/jpeg', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp'}
    mime_type = mime_map.get(suffix, 'image/jpeg')

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-image",
            contents=[
                types.Part.from_bytes(data=image_bytes, mime_type=mime_type),
                PROMPT
            ],
            config=types.GenerateContentConfig(
                response_modalities=["image", "text"],
            )
        )

        # Extract generated image
        for part in response.candidates[0].content.parts:
            if part.inline_data is not None:
                # Save as PNG
                output_path.write_bytes(part.inline_data.data)
                print(f"  ✓ Saved: {output_path.name}")
                return True

        print(f"  ✗ No image in response for {input_path.name}")
        if response.candidates[0].content.parts:
            for part in response.candidates[0].content.parts:
                if part.text:
                    print(f"    Response text: {part.text[:200]}")
        return False

    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def process_directory(dir_path: Path):
    """Process all images in a directory."""
    output_dir = dir_path / "outlines"
    output_dir.mkdir(exist_ok=True)

    extensions = {'.jpeg', '.jpg', '.png', '.webp'}
    images = sorted([f for f in dir_path.iterdir()
                     if f.suffix.lower() in extensions and f.is_file()])

    print(f"\n{'='*50}")
    print(f"Directory: {dir_path.name} ({len(images)} images)")
    print(f"Output: {output_dir}")
    print(f"{'='*50}")

    success = 0
    for i, img in enumerate(images, 1):
        output_name = img.stem + "_outline.png"
        output_path = output_dir / output_name

        if output_path.exists():
            print(f"  Skipping (already exists): {output_name}")
            success += 1
            continue

        print(f"\n[{i}/{len(images)}]")
        if convert_image(img, output_path):
            success += 1

        # Rate limiting - Gemini free tier has limits
        if i < len(images):
            time.sleep(12)

    print(f"\n{dir_path.name}: {success}/{len(images)} completed")
    return success, len(images)


def main():
    base = Path.cwd()
    # Process all subdirectories that contain image files (exclude hidden dirs and outlines/)
    dirs = sorted([
        d for d in base.iterdir()
        if d.is_dir() and not d.name.startswith('.') and d.name != 'outlines'
        and any(f.suffix.lower() in {'.jpeg', '.jpg', '.png', '.webp'} for f in d.iterdir() if f.is_file())
    ])

    # If a specific directory or file is passed as argument, process only that
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
        if target.is_file():
            output_dir = target.parent / "outlines"
            output_dir.mkdir(exist_ok=True)
            output_path = output_dir / (target.stem + "_outline.png")
            convert_image(target, output_path)
            return
        elif target.is_dir():
            dirs = [target]

    total_success = 0
    total_images = 0
    for d in dirs:
        if d.exists():
            s, t = process_directory(d)
            total_success += s
            total_images += t

    print(f"\n{'='*50}")
    print(f"TOTAL: {total_success}/{total_images} images converted")
    print(f"{'='*50}")


if __name__ == "__main__":
    main()
