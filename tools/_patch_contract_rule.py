# -*- coding: utf-8 -*-
p = r'D:\000-MyAi\01-任务目录\资料归类规则.md'
t = open(p, encoding='utf-8').read()

anchor = "### 交付件命名"
addition = """### 合同编号规则

格式：`两位机构/业务代码 - YYYYMMDD - 后缀`

**已确认的代码（Alan 2026-11-02 亲述）：**

| 代码 | 含义 | 来源 |
| --- | --- | --- |
| `JR` | **J**ingtong design（境桐设计）+ **R**（室内设计英文首字母） | ✅ Alan 确认 |

**后缀：**

| 后缀 | 含义 |
| --- | --- |
| `-A` | 主合同（第一份） |
| `-S1` | 补充协议第一份，与主合同共用同一个日期基础号 |

**日期段：** 8 位 `YYYYMMDD`，取合同日期。

**示例：** `JR-20261028-A` = 境桐室内设计 / 2026-10-28 / 主合同

**待补充：** `EH`、`FS`、`HA` 的含义未确认。FS 系列一律带 `HA`（FS-20260731HA、FS-20260923HA、FS-20261017HA），疑为同一套命名体系。

### 交付件命名"""

assert anchor in t
t = t.replace(anchor, addition, 1)
open(p, 'w', encoding='utf-8', newline='').write(t)
print('已写入，文件长度', len(t))
