# Portrait Outline Skill for Claude Code

A Claude Code skill that converts portrait photos into blue ballpoint pen ink illustrations using the Gemini API.

## Setup

1. **Install the Python dependency:**

   ```bash
   pip install google-genai
   ```

2. **Set your Gemini API key:**

   ```bash
   export GEMINI_API_KEY="your-key-here"
   ```

   Get a key at https://aistudio.google.com/apikey

3. **Copy into your project:**

   ```
   your-project/
   ├── .claude/skills/convert-outline/SKILL.md
   └── convert.py
   ```

## Usage

In Claude Code, run:

```
/convert-outline path/to/photo.jpg
```

Or just give a name and it will search your project's subdirectories:

```
/convert-outline Zach
```

The output is saved to `<parent-dir>/outlines/<name>_outline.png`.

## Standalone usage

You can also run the script directly:

```bash
# Convert a single image
python3 convert.py photo.jpg

# Convert all images in all subdirectories
python3 convert.py
```

## Supported formats

JPEG, PNG, WebP
