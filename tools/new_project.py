# -*- coding: utf-8 -*-
"""
新建项目档案（开档）

用法:
    py -3.11 new_project.py --name "上海-崇明-XX别墅-王总" --date 2026-11-05 --type R
    py -3.11 new_project.py --name "..." --date 2026-11-05 --type C --dry-run

参数:
    --name     项目名，不含日期前缀。建议格式：地区-小区-房号-客户
    --date     建档日期 YYYY-MM-DD，默认今天
    --type     项目类型 R=住宅 / C=商业，决定合同前缀 JR- / JC-
    --client   客户姓名（可选）
    --addr     项目地址（可选）
    --no-d     不在 D 盘镜像建档（默认会建）
    --dry-run  只打印将要做什么，不实际创建

行为:
    1. 在 F:\060-自由空间公司项目\02公司进行中文件\ 建 YYYY-MM-DD项目名
    2. 按 0000-00-00新建档模板 复制 13 个子目录（含二级）
    3. 生成 README.MD 记录项目信息与合同编号规则
    4. 在 D:\000-MyAi\01-任务目录 建对应镜像目录（可关）
    5. 不修改任何已有文件
"""
import argparse
import os
import shutil
import sys
from datetime import date

TEMPLATE = r'F:\060-自由空间公司项目\02公司进行中文件\0000-00-00新建档模板'
F_BASE = r'F:\060-自由空间公司项目\02公司进行中文件'
D_BASE = r'D:\000-MyAi\01-任务目录'

TYPE_MAP = {
    'R': ('住宅', 'Residential Design', 'JR'),
    'C': ('商业', 'Commercial space design', 'JC'),
}

README_TMPL = """# {full}

## 目标

{desc}

## 当前状态

新开档 —— 待启动。

## 关键信息

- **项目类型：** {type_cn} {type_letter}（{type_en} → 合同 {prefix}-）
- **建档日期：** {created}
- **客户：** {client}
- **项目地址：** {addr}

## 合同编号

格式：`{prefix}-YYYYMMDD-后缀`

- 前缀 `{prefix}` = 境桐设计 · {type_cn}空间设计
- 日期段填**合同签订日**，不是建档日
- 后缀 `-A` 是当天第 1 份合同，`-B` 第 2 份，以此类推
- 补充协议用 `-S1` `-S2` `-S3`

签合同后请把文件放进 `13合同/`，文件名用完整编号。

## 目录说明

| 目录 | 放什么 |
| --- | --- |
| `01 客户提供资料` | 客户给的原图、需求表、参考 |
| `02 参考资料` | 找来的参考案例、图片 |
| `03 前期图纸` | 原始测量、建筑图 |
| `04 溝通意见` | 沟通记录、会议纪要 |
| `05 PPT` | 方案汇报 PPT |
| `06 施工图制作过程` | 平面/立面/大样/设备/竣工图 |
| `07 SU模型` | 空间模型、材质、组件 |
| `08 效果图` | 全景、角度效果图 |
| `09 施工图确定稿` | 定稿施工图 |
| `10 材料表` | 材料清单、封样 |
| `11现场照片` | 室内、室外现场 |
| `12文档` | 设计说明、文案 |
| `13合同` | 合同、补充协议、保密协议 |

## 待办

- [ ] 客户需求确认（填《生活方式调研表》）
- [ ] 现场复尺
- [ ] 出平面方案
- [ ] 签合同（编号 {prefix}-YYYYMMDD-A）

## 变更记录

- {created} 建档
"""


def build_tree(root, dry):
    """按模板建 13 个一级目录及其二级"""
    created = []
    if not os.path.isdir(TEMPLATE):
        raise SystemExit(f'模板不存在: {TEMPLATE}')
    for name in sorted(os.listdir(TEMPLATE)):
        src = os.path.join(TEMPLATE, name)
        if not os.path.isdir(src):
            continue
        dst = os.path.join(root, name)
        created.append(name)
        if dry:
            subs = [s for s in sorted(os.listdir(src)) if os.path.isdir(os.path.join(src, s))]
            for s in subs:
                created.append(f'    └ {s}')
            continue
        os.makedirs(dst, exist_ok=True)
        for s in sorted(os.listdir(src)):
            if os.path.isdir(os.path.join(src, s)):
                os.makedirs(os.path.join(dst, s), exist_ok=True)
                created.append(f'    └ {s}')
    return created


def main():
    ap = argparse.ArgumentParser(description='新建项目档案')
    ap.add_argument('--name', required=True, help='项目名（不含日期）')
    ap.add_argument('--date', default=date.today().isoformat(), help='建档日期 YYYY-MM-DD')
    ap.add_argument('--type', required=True, choices=['R', 'C'], help='R=住宅 C=商业')
    ap.add_argument('--client', default='（待填）', help='客户姓名')
    ap.add_argument('--addr', default='（待填）', help='项目地址')
    ap.add_argument('--desc', default='（待填）', help='一句话项目描述')
    ap.add_argument('--no-d', action='store_true', help='不在 D 盘镜像建档')
    ap.add_argument('--dry-run', action='store_true', help='只预览不创建')
    a = ap.parse_args()

    type_cn, type_en, prefix = TYPE_MAP[a.type]
    full = f'{a.date}{a.name}'
    f_root = os.path.join(F_BASE, full)
    d_root = os.path.join(D_BASE, full)

    print(f'项目名   : {full}')
    print(f'类型     : {type_cn} {a.type} → 合同前缀 {prefix}-')
    print(f'F 盘路径 : {f_root}')
    if not a.no_d:
        print(f'D 盘镜像 : {d_root}')
    print(f'模式     : {"预览（不创建）" if a.dry_run else "实际创建"}')
    print()

    # 冲突检查
    for p in [f_root] + ([] if a.no_d else [d_root]):
        if os.path.exists(p):
            raise SystemExit(f'已存在，拒绝覆盖: {p}')

    # F 盘
    if not a.dry_run:
        os.makedirs(f_root, exist_ok=True)
    print('目录结构：')
    tree = build_tree(f_root, a.dry_run)
    for t in tree:
        print('  ' + t)

    # README
    content = README_TMPL.format(
        full=full, desc=a.desc, type_cn=type_cn, type_letter=a.type,
        type_en=type_en, prefix=prefix, created=a.date,
        client=a.client, addr=a.addr,
    )
    if not a.dry_run:
        with open(os.path.join(f_root, 'README.MD'), 'w', encoding='utf-8', newline='') as f:
            f.write(content)
        print('\nREADME.MD 已写入 F 盘')

    # D 盘镜像
    if not a.no_d:
        if not a.dry_run:
            os.makedirs(d_root, exist_ok=True)
            with open(os.path.join(d_root, 'README.MD'), 'w', encoding='utf-8', newline='') as f:
                f.write(content)
        print('D 盘镜像已建档（含 README.MD）')

    print()
    if a.dry_run:
        print('预览完成。确认无误后去掉 --dry-run 执行。')
    else:
        print('开档完成。')
        print(f'合同编号将是：{prefix}-YYYYMMDD-A')


if __name__ == '__main__':
    main()
