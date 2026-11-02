from PIL import Image, ImageEnhance

filepath = r"C:\Users\Administrator\Desktop\00_场景号5.png"

img = Image.open(filepath)
enhancer = ImageEnhance.Brightness(img)
img_bright = enhancer.enhance(1.3)  # 调亮30%

img_bright.save(filepath, quality=95)
print(f"Done: {filepath}")
