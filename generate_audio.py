
from gtts import gTTS
from pathlib import Path
import time

ROOT = Path(__file__).resolve().parent
AUDIO_DIR = ROOT / "frontend" / "public" / "audio"

AUDIO_DIR.mkdir(parents=True, exist_ok=True)

LETTERS = [
    "অ", "আ", "ই", "ঈ", "উ", "ঊ",
    "ঋ", "এ", "ঐ", "ও", "ঔ",
    "ক", "খ", "গ", "ঘ", "ঙ",
    "চ", "ছ", "জ", "ঝ", "ঞ",
    "ট", "ঠ", "ড", "ঢ", "ণ",
    "ত", "থ", "দ", "ধ", "ন",
    "প", "ফ", "ব", "ভ", "ম",
    "য", "র", "ল", "শ", "ষ",
    "স", "হ", "ড়", "ঢ়", "য়",
    "ৎ", "ং", "ঃ", "ঁ"
]

PRONUNCIATIONS = {
    "অ": "স্বরে অ",
    "আ": "স্বরে আ",
    "ই": "হ্রস্ব ই",
    "ঈ": "দীর্ঘ ঈ",
    "উ": "হ্রস্ব উ",
    "ঊ": "দীর্ঘ ঊ",
    "ণ": "মূর্ধন্য ণ",
    "ন": "দন্ত্য ন",
    "য": "অন্তঃস্থ য",
    "শ": "তালব্য শ",
    "ষ": "মূর্ধন্য ষ",
    "স": "দন্ত্য স",
    "ৎ": "খণ্ড ত",
    "ং": "অনুস্বার",
    "ঃ": "বিসর্গ",
    "ঁ": "চন্দ্রবিন্দু"
}

success = 0
failed = []

print("Generating Bengali pronunciation audio...")
print("-" * 45)

for index, letter in enumerate(LETTERS, start=1):

    filename = "_".join(
        format(ord(char), "04x") for char in letter
    ) + ".mp3"

    output = AUDIO_DIR / filename
    temp = AUDIO_DIR / (filename + ".tmp")

    if output.exists() and output.stat().st_size > 0:
        print(f"[{index}/{len(LETTERS)}] Already exists: {letter}")
        success += 1
        continue

    try:
        text = PRONUNCIATIONS.get(letter, letter)

        tts = gTTS(
            text=text,
            lang="bn",
            slow=False
        )

        tts.save(str(temp))
        temp.replace(output)

        print(f"[{index}/{len(LETTERS)}] Created: {letter}")
        success += 1

        time.sleep(1)

    except Exception as error:
        temp.unlink(missing_ok=True)
        failed.append(letter)
        print(f"Failed: {letter} - {error}")

print("-" * 45)
print(f"Successful: {success}/{len(LETTERS)}")
print(f"Failed: {len(failed)}")
print(f"Audio folder: {AUDIO_DIR}")

if failed:
    print("Failed letters:", ", ".join(failed))
    print("Run this script again to retry.")
else:
    print("All Bengali audio files generated!")
