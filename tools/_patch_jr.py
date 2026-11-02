# -*- coding: utf-8 -*-
p = r'D:\000-MyAi\01-任务目录\资料归类规则.md'
t = open(p, encoding='utf-8').read()

old = """**已确认的代码（Alan 2026-11-02 亲述）：**

| 代码 | 含义 | 来源 |
| --- | --- | --- |
| `JR` | **J**ingtong design（境桐设计）+ **R**esidential Design（住宅设计） | ✅ Alan 2026-11-02 确认 |
"""

new = """**代码位结构：`机构字母 + 业务字母`（Alan 2026-11-02 亲述）**

机构字母：

| 字母 | 含义 |
| --- | --- |
| `J` | **J**ingtong Design（境桐设计咨询有限公司） |

业务字母：

| 字母 | 含义 | 来源 |
| --- | --- | --- |
| `R` | **R**esidential Design（住宅空间设计） | ✅ Alan 确认 |
| `C` | **C**ommercial space design（商业空间设计） | ✅ Alan 确认 |

组合：

| 代码 | 含义 |
| --- | --- |
| `JR` | 境桐 · 住宅空间设计 |
| `JC` | 境桐 · 商业空间设计 |

规律：**J 固定，第二位随业务类型变。** 判断项目属住宅还是商业，取对应字母。
"""

assert old in t, 'not found'
t = t.replace(old, new)

t = t.replace(
    "**示例：** `JR-20261028-A` = 境桐设计·住宅设计 / 2026-10-28 / 当天第 1 份合同",
    """**示例：**
- `JR-20261028-A` = 境桐·住宅设计 / 2026-10-28 / 当天第 1 份合同
- `JC-YYYYMMDD-A` = 境桐·商业空间设计 / 当日 / 当天第 1 份合同"""
)

t = t.replace(
    "**待补充（不要猜）：** `EH`、`FS`、`HA` 的含义均未确认。",
    "**待补充（不要猜）：** `EH`、`FS`、`HA` 的含义均未确认。推测同为字母缩写体系，但无依据，不套用。"
)

open(p, 'w', encoding='utf-8', newline='').write(t)
i = t.find('### 合同编号规则')
j = t.find('### 交付件命名')
print(t[i:j])
