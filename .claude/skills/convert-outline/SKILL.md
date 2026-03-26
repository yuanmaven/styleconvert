---
name: convert-outline
description: Convert a portrait photo to a blue ballpoint pen ink outline illustration using the Gemini API. Use when the user asks to convert, outline, or illustrate a portrait image.
argument-hint: <image-path>
allowed-tools: Read, Bash, Glob, Grep
---

Convert a portrait photo into a blue ballpoint pen ink outline illustration using the Gemini API and the project's `convert.py` script.

## Input

`$ARGUMENTS` — path to the image file (JPEG, PNG, or WebP). If a name is given without a path, search the project's subdirectories for a matching image file.

## Steps

1. **Locate the image**: If a full path is provided, use it directly. If only a name is given (e.g. "Zach"), search subdirectories of the project root for a matching image file (case-insensitive).

2. **Check for existing outline**: Look in the `outlines/` subdirectory of the image's parent folder. If `<name>_outline.png` already exists, show the user the existing outline and ask if they want to regenerate it.

3. **Run the conversion**: Execute the convert script:
   ```
   GEMINI_API_KEY="$GEMINI_API_KEY" python3 convert.py <image-path>
   ```
   The `GEMINI_API_KEY` environment variable must be set. If not available, check !`echo $GEMINI_API_KEY` or ask the user to provide it.

4. **Verify and display**: Read the output image at `<parent>/outlines/<name>_outline.png` to show the result to the user.

## Environment

- Script location: `convert.py` in the project root
- Gemini model: `gemini-2.5-flash-image`
- Output format: PNG saved to `<parent>/outlines/<name>_outline.png`
- Python dependency: `google-genai` (`pip install google-genai`)

## Error Handling

- If the API key is missing, ask the user to set `GEMINI_API_KEY`
- If the image is not found, list available images and ask the user to clarify
- If the Gemini API returns no image, report the error text from the response
