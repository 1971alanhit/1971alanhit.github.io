from PIL import Image, ImageFilter, ImageEnhance
import os

src = r"C:\Users\Administrator\.openclaw\workspace\ctcc_photos"
out = r"C:\Users\Administrator\.openclaw\workspace\ctcc_photos_enhanced"
os.makedirs(out, exist_ok=True)

files = [f for f in os.listdir(src) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
print(f"Found {len(files)} images: {files}")

for f in files:
    img = Image.open(os.path.join(src, f))
    # Unsharp mask for clarity enhancement
    sharpened = img.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=3))
    # Slight contrast enhancement
    enhancer = ImageEnhance.Contrast(sharpened)
    final = enhancer.enhance(1.1)
    out_path = os.path.join(out, f)
    final.save(out_path, quality=95)
    print(f"Saved: {out_path}")

print("Done!")
