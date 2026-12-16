# AI 开发实践工具箱

**说出你想做的事，让 AI 找工具、动手、验证。** 你来判断结果好不好用。

[第一次做项目，帮我准备好](skills/project-start/config.md) · [我遇到了问题](#遇到什么问题) · [找工具和技能](tools/README.md) · [看真实经历](notes/README.md)

[看七个技能如何配合](tools/chain.md) · [我只负责验收，先不发给同事](tools/chain.md#只验收不改代码) · [我装的技能同事能用吗](tools/chain.md#我装了技能同事也能用吗)

**旧项目又有新想法？** [让 AI 先找出不能改丢的部分](tools/choose.md#新需求会不会改坏旧体验)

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

```text
实际卡点 → 试一种办法
              ↓
        复验效果与代价
              ↓
   留为案例 / 改现有工具
       / 做新技能或脚本
              ↓
        下次任务再验证
```

例如，换人时总要重讲背景，后来把目标、已确认决定和验收方法整理成了[交接技能](tools/choose.md#让下一位接着做)。[看实践记录](notes/README.md) · [周五怎么选值得改的事](notes/weekly/README.md)
