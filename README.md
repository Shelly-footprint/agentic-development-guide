# AI 开发实践工具箱

**给 AI 一个目标，你只在关键处做决定。** 先点最像你现在处境的那一项。

| 我现在想做什么 | 点进去能拿到什么 |
|---|---|
| [第一次开始](skills/project-start/config.md) | 一段开工指令，AI 带你配置 |
| [现有产品要加功能](practices/README.md#加一个功能会动到哪里) | 一张图看新要求会不会改掉旧承诺 |
| [我只负责验收，先不发给同事](tools/chain.md#只验收不改代码) | 试用步骤和一条写好的反馈 |
| [换人继续做](collaboration/updates.md#换人交接卡) | 接手人不用翻聊天也能复述下一步 |

[看七个技能如何配合](tools/chain.md) · [我装的技能同事能用吗](tools/chain.md#我装了技能同事也能用吗) · [按问题看图](#按问题看图)

[找工具和技能](tools/README.md) · [看真实经历](notes/README.md) · [我遇到了问题](#遇到什么问题)

## 不知道选哪个？把这段交给 AI

```text
我想解决的问题是……
先找出我卡在哪一步。
请在我提供的工具箱里找
最合适的一种办法。
优先用现有能力，能直接做
就不增加工具。读不到资料
请说明，不要假装用过技能。
先说明需要我决定的事，
在授权范围内动手并验证。
最后给我一个能亲自试的结果。
```

把第一行换成自己的话，再附上[这份工具箱](https://github.com/Shelly-footprint/agentic-development-guide)或对应技能文件夹。仓库是私有的，没权限时只分享你有权提供的那部分。

## 按问题看图

同一件小事贯穿不同页面。用户记得文章里有「海边」，却忘了标题。先看你卡在了哪一步。

| 想弄清的事 | 看这里 |
|---|---|
| **准备** · 装完为什么还不能用？ | [安装、项目设置和实际验证](tools/install.md#装完还要做什么) |
| **规划** · 做错方向怎么办？ | [从想法到交付，四次由人决定](skills/journey-review/references/SOP.md#完整开发流程) |
| **设计** · 两版除了颜色还有什么区别？ | [搜关键词，还是翻最近记录](practices/README.md#两条路怎么比) |
| **协作** · 谁提建议，谁能拍板？ | [人和 AI 怎么分工](collaboration/working-agreement.md#一张图看懂我们怎么配合) · [主 AI 怎样分配工作](skills/journey-review/references/SOP.md#谁负责什么) |
| **改代码** · 为什么不在正式版直接改？ | [分支、评审和合并](practices/delivery.md#为什么先开分支) |
| **等结果** · AI 还在做还是停了？ | [查看进度与恢复工作](practices/delivery.md#长任务去哪里看) |
| **省费用** · 什么时候值得分工？ | [比较做法和返工成本](practices/automation.md#什么时候值得分工) |
| **复盘** · 怎么把踩坑变成下一次的工具？ | [决定留笔记、做脚本还是写技能](notes/weekly/README.md#周五怎么整理) |

想直接照着做，打开[六条能单独复制的指令和填好的例子](templates.md)。

## 遇到什么问题

| 你现在的麻烦 | 让 AI 帮你做 |
|---|---|
| 新功能会不会影响旧用户 | [演练一次增量评审](tools/choose.md#新需求会不会改坏旧体验) |
| 待办很多，怕重复做或拿错版本 | [先查哪些真的能动手](tools/choose.md#这批任务现在能开工吗) |
| 刚装好开发助手，不知道下一步 | [检查项目，展开看配置](skills/project-start/config.md) |
| 已经装了技能，AI 还是不会用 | [区分安装、项目设置和权限](tools/install.md#装完还要做什么) |
| 还没讲清楚，AI 就开始写代码 | [先比较用户怎么用](tools/choose.md#动手前先试两条路) |
| AI 说做完了，我还是用不明白 | [换一个 AI 独立验收](tools/choose.md#交付前替我试一次) |
| 每次换人都要从头讲 | [把一件事交接清楚](tools/choose.md#让下一位接着做) |
| 想省费用，又怕影响质量 | [先判断值不值得分工](tools/choose.md#控制多模型协作成本) |
| 不知道长任务做到哪里 | [去 GitHub 看进度](practices/delivery.md#长任务去哪里看) |
| 有报错、旧项目混乱或想提速 | [按问题选一条指令](practices/automation.md) |
| 每次都得提醒 AI 同样的事 | [复用协作约定](collaboration/working-agreement.md) · [换工具时核对版本](collaboration/updates.md) |

**想先试试效果？** [用虚构收藏体验一次修复](start/README.md)。不用连接 GitHub，也可以直接开始自己的项目。

<details>
<summary>想了解一次开发怎么分工，或直接拿模板？</summary>

- [完整流程图](skills/journey-review/references/SOP.md#完整开发流程) · [谁做决定，谁来复核](skills/journey-review/references/SOP.md#谁负责什么)
- [独立评审计划](skills/journey-review/references/SOP.md#请另一个-ai-挑错) · [五条常用指令](skills/journey-review/references/SOP.md#五条可以直接复制的指令) · [六份模板](templates.md)
- [开发技能](tools/development.md) · [设计与办公](tools/workspace.md) · [飞书](tools/lark.md) · [营销工具](https://github.com/Shelly-footprint/marketing)（单独授权）
- [实战方法](practices/README.md) · [工具验证记录](tools/evidence.md) · [安装与试用](tools/install.md)

</details>

## 一条经验怎样变成 AI 能用的工具

换人时总要重讲背景。先留一份[有实际结果的交接示例](practices/delivery.md#怎么让下一位-ai-接手)，反复漏掉授权和版本，再把这些判断交给[交接技能](tools/choose.md#让下一位接着做)。下次换人，看他能不能不翻聊天就说出第一步和不能做的事。

[真实经历](notes/README.md) · [周五如何判断效果](notes/weekly/README.md) · [协作约定如何更新](collaboration/updates.md) · [手册如何维护与试读](AGENTS.md)
