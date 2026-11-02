from PIL import Image
import os
import cv2
import numpy as np

# 路径配置
frames_dir = r"F:\060-自由空间公司项目\02公司进行中文件\2025-11-18温州鳌江英伦首府11幢06号\07 SU模型\04道具动画"
sky_path = r"C:\Users\Administrator\.openclaw\media\tool-image-generation\image-1---18a9644c-8779-41e0-8516-81fb43c60f23.png"
output_dir = r"C:\Users\Administrator\Desktop\animation_frames"
mp4_path = r"C:\Users\Administrator\Desktop\folding_ladder_animation.mp4"

# 创建输出目录
os.makedirs(output_dir, exist_ok=True)

# 加载蓝天白云背景
sky = Image.open(sky_path).convert("RGBA")
sky_w, sky_h = sky.size
print(f"背景尺寸: {sky_w}x{sky_h}")

# 获取所有png图片，按文件名排序
images = sorted([f for f in os.listdir(frames_dir) if f.lower().endswith('.png')])
print(f"找到 {len(images)} 张图片")

# 处理每张图片：放到背景上，保存帧
frame_paths = []
for i, img_name in enumerate(images):
    img_path = os.path.join(frames_dir, img_name)
    fg = Image.open(img_path).convert("RGBA")
    
    fg_w, fg_h = fg.size
    # 居中放置
    x = (sky_w - fg_w) // 2
    y = (sky_h - fg_h) // 2
    
    # 合成到背景上
    composite = Image.new("RGBA", sky.size, (0, 0, 0, 0))
    composite.paste(sky, (0, 0))
    composite.paste(fg, (x, y), fg)
    
    # 保存帧
    frame_path = os.path.join(output_dir, f"frame_{i:04d}.png")
    composite.convert("RGB").save(frame_path, "PNG")
    frame_paths.append(frame_path)
    
    if (i + 1) % 10 == 0:
        print(f"已处理 {i+1}/{len(images)} 张")

print(f"帧保存完成: {len(frame_paths)} 帧")

# 用OpenCV合成MP4 (25fps)
first_frame = cv2.imread(frame_paths[0])
h, w = first_frame.shape[:2]
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(mp4_path, fourcc, 25.0, (w, h))

for i, fp in enumerate(frame_paths):
    frame = cv2.imread(fp)
    out.write(frame)
    # 每帧停留0.08秒，最后一帧停留1秒
    if i < len(frame_paths) - 1:
        for _ in range(1):  # 单倍速
            out.write(frame)
    else:
        for _ in range(12):  # 最后一帧延长
            out.write(frame)

out.release()
print(f"MP4生成成功: {mp4_path}")

# 清理临时帧
import shutil
shutil.rmtree(output_dir)
print("临时帧已清理")
