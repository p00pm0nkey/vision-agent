from PIL import ImageGrab
from io import BytesIO
from pathlib import Path
from collections import deque
from vision import analyze_image
from plyer import notification
import time
import hashlib

# Configuration
IMAGE_DIR = Path("images")
MAX_IMAGES = 20

# Setup
IMAGE_DIR.mkdir(exist_ok=True)

last_hash = None
recent_images = deque(maxlen=MAX_IMAGES)


def cleanup_old_images():
    images = sorted(
        IMAGE_DIR.glob("*.png"),
        key=lambda p: p.stat().st_mtime
    )

    while len(images) > MAX_IMAGES:
        oldest = images.pop(0)
        oldest.unlink()
        print(f"Deleted {oldest}")


print("Watching clipboard...")
print(f"Keeping last {MAX_IMAGES} images")

while True:
    try:
        img = ImageGrab.grabclipboard()

        # Only process actual images
        if img is not None and hasattr(img, "save"):

            buffer = BytesIO()
            img.save(buffer, format="PNG")

            image_bytes = buffer.getvalue()
            current_hash = hashlib.md5(image_bytes).hexdigest()

            if current_hash != last_hash:
                last_hash = current_hash

                filename = IMAGE_DIR / f"{int(time.time())}.png"
                img.save(filename)

                recent_images.append(str(filename))

                print(f"Saved {filename}")

                print("Analyzing image...")

                description = analyze_image(filename)

                print("\n=== IMAGE DESCRIPTION ===")
                print(description)
                print("=========================\n")

                notification.notify(
                    title="Clipboard Vision Agent",
                    message=description[:250],
                    timeout=10
                )

                cleanup_old_images()

        time.sleep(1)

    except Exception as e:
        print("Error:", e)
        time.sleep(1)