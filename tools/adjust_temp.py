import os
from PIL import Image
import glob
import sys

sys.stdout.reconfigure(encoding='utf-8')

def kelvin_to_rgb(k):
    k = max(1000, min(k, 40000))
    k /= 100.0

    if k <= 66:
        red = 255
        green = 99.4708025861 * (k ** (1.0 / 3.0)) - 161.1195681661 if k > 0 else 0
        if k <= 19:
            blue = 0
        else:
            blue = 138.5177312231 * ((k - 10) ** (1.0 / 3.0)) - 305.0447927307
    else:
        red = 329.698727446 * ((k - 60) ** (-0.1332047592))
        green = 288.1221695283 * ((k - 60) ** (-0.0755148492))
        blue = 255

    return (
        max(0, min(255, red)) / 255.0,
        max(0, min(255, green)) / 255.0,
        max(0, min(255, blue)) / 255.0
    )


def apply_temp_shift(img, source_k, target_k):
    src = kelvin_to_rgb(source_k)
    tgt = kelvin_to_rgb(target_k)

    r_scale = max(0.1, min(tgt[0] / src[0], 3.0))
    g_scale = max(0.1, min(tgt[1] / src[1], 3.0))
    b_scale = max(0.1, min(tgt[2] / src[2], 3.0))

    def scale_band(band, s):
        lut = [min(255, int(i * s)) for i in range(256)]
        return band.point(lut)

    r, g, b = img.split()
    r2 = scale_band(r, r_scale)
    g2 = scale_band(g, g_scale)
    b2 = scale_band(b, b_scale)
    return Image.merge('RGB', (r2, g2, b2))


# 当前图片已经是 4000K 处理后的状态，进一步调整到 5500K
SOURCE_K = 4000
TARGET_K = 5500

BASE_DIR = r"C:\Users\Administrator\Desktop\半岛花园"

extensions = ['*.jpg', '*.jpeg', '*.png', '*.webp', '*.bmp', '*.tiff']
files = []
for ext in extensions:
    files.extend(glob.glob(os.path.join(BASE_DIR, '**', ext), recursive=True))

files.sort()
print(f'Total: {len(files)} images')
print(f'Temp shift: {SOURCE_K}K -> {TARGET_K}K')
print('')

ok, fail = 0, 0
for i, filepath in enumerate(files, 1):
    try:
        img = Image.open(filepath)
        if img.mode != 'RGB':
            img = img.convert('RGB')
        adjusted = apply_temp_shift(img, SOURCE_K, TARGET_K)
        adjusted.save(filepath, quality=95)
        rel = os.path.relpath(filepath, BASE_DIR)
        print(f'[{i}/{len(files)}] OK  {rel}')
        ok += 1
    except Exception as e:
        rel = os.path.relpath(filepath, BASE_DIR)
        print(f'[{i}/{len(files)}] FAIL  {rel}: {e}')
        fail += 1

print(f'')
print(f'Done. {ok} ok, {fail} failed.')
