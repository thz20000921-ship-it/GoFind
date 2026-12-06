# GoFind — 专业获客运营决策大脑

**你负责真人实拍、做动画、发布并把客户加到微信成交；GoFind 坐镇后方，只给你做能出单的专业获客决策。**

吃透 **视频号（当前首要单点打穿阵地）· 小红书 · 抖音** 的推荐机制、0粉冷启动破冰、搜索 SEO 截流、防限流红线与小额付费加热（微信豆 / 薯条 / DOU+），砍掉一切“当网红慢慢养号攒泛粉”的弯路——**每一条决策只为了让精准客户看完算清省钱省力真账，立刻想买你的产品并加你微信。**

## 新开对话框怎么用？（直接输入「菜单」）

在项目根目录打开任意新对话，让 Agent 先读 [AGENTS.md](AGENTS.md)，直接输入 **「菜单」** 两个字，它会实时扫描本地业务工作台，给你拉出三块面板：

1. **这个项目能干什么**：列出 `[1]～[5]` 全套获客操盘动作菜单，回编号或说大白话即可点单；
2. **现在正在干的事情**：实时汇报当前正在推进的产品、跑在哪一步（等拍片 / 待审片 / 等 24h 数据）、眼下唯一待办；
3. **已经干完的事情**：清晰汇总已经做完的基建、已发视频批次、拿到的真实加微/成交战果与排雷经验。

## 项目五大清晰分类结构

仓库已彻底剔除所有历史冗余杂物，只保留 100% 纯粹的获客运营核心资产：

| 分类分区 | 目录 / 入口 | 装的是什么 |
| --- | --- | --- |
| **1. 总控与菜单入口** | [AGENTS.md](AGENTS.md) · `README.md` | 「菜单」唤醒协议、六条铁骨防甩锅原则、全局分类路由 |
| **2. 五步实战操盘卡** | `sops/` | [01-账号定位与起号基建](sops/01-账号定位与起号基建.md) · [02-选题矩阵与SEO排期](sops/02-选题矩阵与SEO排期.md) · [03-出脚本与获客钩子](sops/03-出脚本与获客钩子.md) · [04-审成品视频把关](sops/04-审成品视频把关.md) · [05-数据诊断与迭代决策](sops/05-数据诊断与迭代决策.md) |
| **3. 获客专业知识库** | [knowledge/INDEX.md](knowledge/INDEX.md) | • `methods/`：12 张硬核获客方法卡（含 [0粉起号、三大卖货武器与小额投流总纲](knowledge/methods/account-matrix-playbook.md)、[真人顺嘴口播与双流程精工卡](knowledge/methods/spoken-script-craft.md)、买点提炼、搜索意图、定价算账、漏斗归因等）<br>• `platforms/`：[微信视频号深度专卡](knowledge/platforms/wechat.md)、[小红书](knowledge/platforms/xiaohongshu.md)、[抖音](knowledge/platforms/douyin.md) 及扩展平台卡<br>• [来源依据登记](knowledge/sources.md) |
| **4. 模板与底线规范** | `templates/` · `docs/` | • `templates/`：[视频获客脚本与锁死审片单](templates/content-brief.md) · [业务底牌与进度板](templates/business.md) · [单次记录](templates/task.md)<br>• `docs/`：[操盘工作流](docs/operations.md) · [业务记忆](docs/memory.md) · [证据规则](docs/evidence.md) · [浏览器只读取证](docs/browser.md) · [工具选择](docs/tools.md) |
| **5. 辅助脚本与工作台** | `scripts/` · `tests/` · `workspaces/` | • `scripts/`：`calc_timing.py`（口播物理秒数、断句气口与去 AI 套话硬检器）· `fetch_xhs.py`（抓小红书/抖音对标原帖）· `check_project.py`（全仓链接与隐私检查）<br>• `tests/`：[操盘行为验收标准](tests/behavior-scenarios.md) 与自动化单测<br>• `workspaces/`：本地私有业务工作台（Git 自动忽略，存放你每个产品的实时进度与战果） |

## 工程完整性检查

代码及原创文档采用 [MIT License](LICENSE)。运行项目自检（需 Python 3.10+）：

```powershell
python -X utf8 scripts/check_project.py
python -X utf8 -m unittest discover -s tests -v
```
