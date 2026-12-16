# 设计、开发与验收工具箱

[返回手册](../README.md) · [十步教程](../skills/journey-review/references/SOP.md)

先确定要解决的问题，再挑一项试用。Skill 是供 AI 重复执行的工作说明，工具负责操作。外部项目只维护来源链接，名称和安装方式以各自说明为准。

| 什么时候用 | 可选工具或 Skill | 第一句可以怎么说 |
| --- | --- | --- |
| 想法还很模糊 | [journey-review](../skills/journey-review/SKILL.md) · 本仓库维护 | 用 $journey-review 给我两条用户路径和最小验证计划，先别改文件。 |
| 梳理术语和漏掉的问题 | [Matt Pocock skills](https://github.com/mattpocock/skills) 中的 grill-with-docs、domain-modeling | 先查已有决定，只问仍然影响结果的问题。 |
| 试交互和视觉 | 同一技能集的 prototype、[unslop](https://github.com/heydamir/unslop) | 同一任务做两条路径，标明区域职责、返回和失败状态。 |
| 写规格、拆任务 | Matt Pocock 的 to-spec、to-tickets | 先给我行为示例、依赖和验收草稿，尚未同意发帖。 |
| 编写和修复 | Matt Pocock 的 tdd、diagnosing-bugs、code-review | 用一个最小失败例子说明问题，修复后用同一例子复测。 |
| 复测网页 | [Playwright](https://playwright.dev/) · 浏览器自动操作 | 模拟第一次使用，试一次取消和恢复。给出截图、尺寸和没测的内容。 |
| 记录选择与交付 | [GitHub Issues](https://docs.github.com/en/issues) 与 [Pull Requests](https://docs.github.com/en/pull-requests) | 先找已有任务，确认目标仓库，列出差异和证据。 |

**注意**　部分技能会直接创建任务或发布内容。只想讨论时，可先用[手写模板](../templates.md)或直接读技能说明。安装第三方工具前确认来源和访问范围。本表是选用建议，不代表所有工具都在每台电脑装好。

## 专项工具入口

[marketing](https://github.com/Shelly-footprint/marketing) 单独维护三类业务流程。进入后先看该仓库的说明，选当前要做的一类。这里只放入口，避免两份技能逐渐出现不同版本。

## 以后如何收录

记录名称、原始来源、解决的问题、最小试用方法、已验证环境、权限和费用注意事项。标注「候选」「亲测」「停用」及依据。失效时补替代方案。团队私有配置、登录信息和未经许可的第三方源码不要收录。
