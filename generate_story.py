
import os
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from google import genai

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing.")

client = genai.Client(api_key=api_key)

now = datetime.now(ZoneInfo("Asia/Kolkata"))
period = "Morning Mystery" if now.hour < 15 else "Evening Horror"

prompt = f"""
You are a professional Hindi horror storyteller.

Create an original Hindi {period} short-video script.

Requirements:
- Approximately 50 seconds of narration.
- A gripping opening in the first 3 seconds.
- Natural spoken Hindi.
- Six cinematic scenes.
- Give visual prompts for all six scenes.
- Mark which scenes suit still images and which suit video.
- Include sound effect suggestions.
- End with a surprising but logical twist.
- Do not copy existing stories.

Format:
TITLE:
NARRATION:
SCENE 1:
SCENE 2:
SCENE 3:
SCENE 4:
SCENE 5:
SCENE 6:
SOUND EFFECTS:
"""

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt
)

story = response.text

if not story:
    raise RuntimeError("Gemini returned an empty story.")

Path("output").mkdir(exist_ok=True)

filename = now.strftime("%Y-%m-%d_%H-%M") + ".txt"
output_file = Path("output") / filename
output_file.write_text(story, encoding="utf-8")

print(f"Story successfully generated: {output_file}")
