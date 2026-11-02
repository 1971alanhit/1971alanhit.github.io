import os
from PIL import Image

def adjust_color_temperature(img, target_kelvin=7000):
    """
    调整图片色温到目标K值
    7000K = 暖白色（比标准日光6500K稍暖）
    通过调整RGB通道比例实现
    """
    # 7000K 比标准日光 6500K 更暖，需要增加红/黄，减少蓝
    # 这次用更温和的系数
    
    temp_factor_r = 1.03   # 轻微增加红色
    temp_factor_g = 1.01   # 轻微增加绿色
    temp_factor_b = 0.96    # 轻微减少蓝色
    
    # 分离通道
    r, g, b = img.split()
    
    # 调整每个通道
    def adjust_channel(ch, factor):
        return ch.point(lambda p: min(255, int(p * factor)))
    
    r_new = adjust_channel(r, temp_factor_r)
    g_new = adjust_channel(g, temp_factor_g)
    b_new = adjust_channel(b, temp_factor_b)
    
    # 合并通道
    return Image.merge('RGB', (r_new, g_new, b_new))

def process_folder(folder_path, target_kelvin=7000):
    """处理文件夹中的所有图片"""
    extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
    processed = []
    failed = []
    
    for root, dirs, files in os.walk(folder_path):
        for filename in files:
            ext = os.path.splitext(filename)[1].lower()
            if ext in extensions:
                filepath = os.path.join(root, filename)
                try:
                    print(f"Processing: {filename}")
                    img = Image.open(filepath)
                    
                    # 保持原始格式和模式，除了RGBA转RGB
                    original_mode = img.mode
                    if original_mode == 'RGBA':
                        background = Image.new('RGB', img.size, (255, 255, 255))
                        background.paste(img, mask=img.split()[3])
                        img = background
                    elif original_mode not in ('RGB', 'L'):
                        img = img.convert('RGB')
                    
                    # 调整色温
                    img_adjusted = adjust_color_temperature(img, target_kelvin)
                    
                    # 保存回原文件（覆盖）
                    img_adjusted.save(filepath, quality=95)
                    processed.append(filename)
                    print(f"  OK: {filename}")
                except Exception as e:
                    failed.append((filename, str(e)))
                    print(f"  FAIL: {filename} - {e}")
    
    return processed, failed

if __name__ == "__main__":
    folder = r"C:\Users\Administrator\Desktop\半岛花园"
    print(f"Starting color temperature adjustment to 7000K...")
    print(f"Folder: {folder}")
    print("-" * 50)
    
    processed, failed = process_folder(folder)
    
    print("-" * 50)
    print(f"Done! Success: {len(processed)}, Failed: {len(failed)}")
    if failed:
        print("Failed files:")
        for name, err in failed:
            print(f"  {name}: {err}")
