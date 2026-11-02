from PIL import Image, ImageEnhance
import numpy as np

filepath = r"C:\Users\Administrator\Desktop\00_场景号5.png"

img = Image.open(filepath)
img = img.convert('RGB')

# 更温和的伽马校正
gamma = 0.93  # 更轻微的提亮

img_array = np.array(img).astype(np.float32) / 255.0
img_array = np.power(img_array, gamma)
img_array = (img_array * 255).astype(np.uint8)

img_bright = Image.fromarray(img_array)
img_bright.save(filepath, quality=95)

print(f"Done: gamma={gamma}")
