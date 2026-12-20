from pathlib import Path
from PIL import Image

INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output")
MAX_WIDTH = 1200
QUALITY = 85


def optimize_images():
    INPUT_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    supported = {".png", ".jpg", ".jpeg"}
    files = [f for f in INPUT_DIR.iterdir() if f.suffix.lower() in supported]

    if not files:
        print("No images found in 'input/' folder. Drop some PNG/JPG files there first!")
        return

    for file in files:
        original_kb = file.stat().st_size / 1024

        with Image.open(file) as img:
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")

            if img.width > MAX_WIDTH:
                ratio = MAX_WIDTH / img.width
                new_height = int(img.height * ratio)
                img = img.resize((MAX_WIDTH, new_height), Image.Resampling.LANCZOS)

            output_path = OUTPUT_DIR / f"{file.stem}.webp"
            img.save(output_path, "WEBP", quality=QUALITY)

        new_kb = output_path.stat().st_size / 1024
        saved_pct = ((original_kb - new_kb) / original_kb) * 100

        print(
            f"Optimized: {file.name} -> {output_path.name} "
            f"({original_kb:.1f} KB -> {new_kb:.1f} KB | Saved {saved_pct:.1f}%)"
        )


if __name__ == "__main__":
    optimize_images()