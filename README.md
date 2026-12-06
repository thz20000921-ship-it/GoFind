# GoFind — 专业获客运营决策大脑

**你负责真人实拍、做动画、发布并把客户加到微信成交；GoFind 坐镇后方，只给你做能出单的专业获客决策。**

吃透 **视频号（当前首要单点打穿阵地）· 小红书 · 抖音** 的推荐机制、0粉冷启动破冰、搜索 SEO 截流、防限流红线与小额付费加热（微信豆 / 薯条 / DOU+），砍掉一切“当网红慢慢养号攒泛粉”的弯路——**每一条决策只为了让精准客户看完算清省钱省力真账，立刻想买你的产品并加你微信。**

## 新开窗口怎么用？（输入「菜单」弹出精致功能目录）

支持多窗口分工并行使用（例如一个窗口写文案、一个窗口挖关键词、一个窗口审视频）。新开任意对话输入 **「菜单」**，即直接弹出极简精致的 **6 大功能卡片面板**（母版见 [menu-widget.html](templates/menu-widget.html)），直接输入功能名或编号即可开干：

- **`01 账号定位`** —— 摸同行、定卖点、搭主页
- **`02 挖关键词`** —— 挖搜索词、排 1～3 条选题
- **`03 写文案`** —— 出真人日常白话视频脚本
- **`04 审视频`** —— 预估流量获客、重审台词与细节
- **`05 看数据`** —— 分析后台数据、定下一步与投流
- **`06 项目管理`** —— 新建/切换产品档案，查看进度

## 项目五大清晰分类结构

仓库已彻底剔除所有历史冗余杂物，只保留 100% 纯粹的获客运营核心资产：

| 分类分区 | 目录 / 入口 | 装的是什么 |
| --- | --- | --- |
| **1. 总控与菜单入口** | [AGENTS.md](AGENTS.md) · `README.md` | 「菜单」唤醒协议、六条铁骨防甩锅原则、全局分类路由 |
| **2. 六步实战操盘卡** | `sops/` | [01-账号定位与起号基建](sops/01-账号定位与起号基建.md) · [02-选题矩阵与SEO排期](sops/02-选题矩阵与SEO排期.md) · [03-出脚本与获客钩子](sops/03-出脚本与获客钩子.md) · [04-审成品视频把关](sops/04-审成品视频把关.md) · [05-数据诊断与迭代决策](sops/05-数据诊断与迭代决策.md) · [06-项目管理与进度看板](sops/06-项目管理与进度看板.md) |
| **3. 获客专业知识库** | [knowledge/INDEX.md](knowledge/INDEX.md) | • `methods/`：12 张硬核获客方法卡（含 [0粉起号、三大卖货武器与小额投流总纲](knowledge/methods/account-matrix-playbook.md)、[真人顺嘴口播与双流程精工卡](knowledge/methods/spoken-script-craft.md)、买点提炼、搜索意图、定价算账、漏斗归因等）<br>• `platforms/`：[微信视频号深度专卡](knowledge/platforms/wechat.md)、[小红书](knowledge/platforms/xiaohongshu.md)、[抖音](knowledge/platforms/douyin.md) 及扩展平台卡<br>• [来源依据登记](knowledge/sources.md) |
| **4. 模板与底线规范** | `templates/` · `docs/` | • `templates/`：[老板通用底卡](templates/owner-memory.md) · [单项目分阶段记忆仓](templates/business.md) · [视频获客脚本与锁死审片单](templates/content-brief.md) · [单次记录](templates/task.md)<br>• `docs/`：[操盘工作流](docs/operations.md) · [双层多项目隔离记忆](docs/memory.md) · [证据规则](docs/evidence.md) · [浏览器只读取证](docs/browser.md) · [工具选择](docs/tools.md) |
| **5. 辅助脚本与工作台** | `scripts/` · `tests/` · `workspaces/` | • `scripts/`：`calc_timing.py`（口播物理秒数、断句气口与去 AI 套话硬检器）· `fetch_xhs.py`（抓小红书/抖音对标原帖）· `check_project.py`（全仓链接与隐私检查）<br>• `tests/`：[操盘行为验收标准](tests/behavior-scenarios.md) 与自动化单测<br>• `workspaces/`：本地私有记忆总仓（Git 自动忽略，含 `_owner/` 个人通用底卡与各项目物理隔离的 `01～06` 分阶段 MD） |

## 工程完整性检查

代码及原创文档采用 [MIT License](LICENSE)。运行项目自检（需 Python 3.10+）：

```powershell
python -X utf8 scripts/check_project.py
python -X utf8 -m unittest discover -s tests -v
```
