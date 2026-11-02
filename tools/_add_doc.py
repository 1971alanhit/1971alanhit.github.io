# -*- coding: utf-8 -*-
p = r'D:\000-MyAi\01-任务目录\README.MD'
t = open(p, encoding='utf-8').read()

add = """

## 开档工具（新建项目档案）

**一条命令建全套目录。**

```powershell
py -3.11 C:\\Users\\Administrator\\.openclaw\\workspace\\tools\\new_project.py `
  --name "上海-崇明-XX别墅-王总" --date 2026-11-05 --type R `
  --client "王总" --addr "上海崇明XX路X号" --desc "别墅室内设计"
```

参数：

- `--name` 项目名，不含日期。建议 `地区-小区-房号-客户`
- `--date` 建档日期，默认今天
- `--type` **必填**。`R`=住宅（合同 JR-）/ `C`=商业（合同 JC-）
- `--client` `--addr` `--desc` 可选，写进 README
- `--dry-run` 先预览，不创建
- `--no-d` 不在 D 盘建镜像

**它会做四件事：**

1. 建 `F:\\060-自由空间公司项目\\02公司进行中文件\\YYYY-MM-DD项目名\\`
2. 按 `0000-00-00新建档模板` 复制 13 个目录（含二级）
3. 生成 README.MD（含合同编号规则、目录说明、待办清单）
4. D 盘镜像同名目录 + README

**已验证：** 2026-11-02 实际建过一次（住宅 + 商业各一次），13 个一级目录、9 个二级目录全部正确，README 为 UTF-8，测试档已清理。

**合同编号提醒：** 开档时只能定前缀（`JR-` / `JC-`），日期段要等**真正签合同那天**才填，不是建档日。
"""

if '## 开档工具' not in t:
    t = t.rstrip() + add + '\n'
    open(p, 'w', encoding='utf-8', newline='').write(t)
    print('已写入')
else:
    print('已存在，跳过')
