# Agentic Development Guide

**让没有开发经验的人，也能借助 AI 把想法变成产品。**

这份指南来自我和 AI 一起做产品的真实经历。这里有试过的开发方法、踩过的坑，还有可以直接交给 AI 用的工具和技能（Skills）。

你不需要先学编程，也不用掌握所有工具。你说清想解决的麻烦，做关键取舍，亲手试用。AI 帮你规划、写代码、测试和整理反馈。

<a name="第一次用-ai-开发先让它修好一个网页"></a>
<a name="开始练习--复制一段话给-ai"></a>

## 从哪里开始？

- **第一次尝试** → [快速开始](start/README.md)　用一段话让 AI 修好网页搜索，亲手对比修复前后。
- **已经有项目** → [加功能前先查影响](practices/README.md#加一个功能会动到哪里)，或[看完整开发流程](skills/journey-review/references/SOP.md#完整开发流程)，了解哪些决定需要你来做。
- **有几个项目，想换助手接着做** → [找回选中的那一版](practices/project-files.md)　查原件、分清用途、保留决定和下一步。
- **想找好用的工具** → [按场景找工具和 Skills](tools/README.md)　找到适合当前任务的工具、使用示例和安装入口。

## 这里有什么？

| 板块 | 能帮你做什么 |
|---|---|
| [快速开始](start/README.md) | 试一次从提出问题到验收结果的全过程，再换成自己的点子。 |
| [开发最佳实践](practices/README.md) | 规划产品、比较两种操作路径，检查新功能会不会改坏旧体验。 |
| [工具与 Skills](tools/README.md) | 找到解决具体问题的工具，把重复交代的步骤交给 AI。 |
| [人机协作](collaboration/working-agreement.md) | 分清谁做决定，怎样让多个 AI 分工、交接、独立评审和控制成本。 |
| [实践笔记](notes/README.md#从真实麻烦找到可复用的办法) | 看真实案例，了解什么做法有效、哪里踩过坑、下次怎样验证。 |

**Skill 是写给 AI 的一份可复用的办事说明。** 比如你说「帮我验收」，[交付前的六层评审](skills/journey-review/references/SOP.md#交给你试用之前)会先让没看过答案的 AI 试一次，再查旧问题有没有解决。看[两位 AI 试用时发现了什么](notes/independent-testing.md)，或查看[验收工具](tools/choose.md#交付前替我试一次)。

## 这个仓库如何持续成长？

```text
       真实开发实践
            ↓
    发现问题和有效做法
            ↓
     验证、复盘、提炼
            ↓
       形成最佳实践
            ↓
 沉淀为工具、Skill 和自动化
            ↓
      帮助下一次开发
            ↺
```

<a name="一条经验怎样变成-ai-能用的工具"></a>

**比如，换个 AI 接手，为什么又要把背景讲一遍？** 只说「取消分享后要回到原稿」，接手者还得猜该改哪一版、能不能动分享权限。我们把目标、版本、不能动的地方和验收办法写进[一份交接说明](practices/delivery.md#怎么让下一位-ai-接手)，再把整理步骤做成[交接技能](tools/choose.md#让下一位接着做)。

下一次换人，就看接手者能否不翻聊天记录，说清第一步和不能做的事。[看这次实践的来龙去脉](notes/weekly/2026-W51.md#从单份交接到批量判断) · [看每周怎样复盘](notes/weekly/README.md)

## 这份指南怎么用？

首页帮你判断这里能解决什么问题、该去哪里。进入对应页面，就能找到具体步骤、示例和可以直接发给 AI 的话。

```text
README（产品首页）
  │
  ├── 我们是谁，提供什么价值
  ├── 有哪些值得使用的内容
  ├── 我们的开发理念
  └── 按你现在的需要选入口
          │
          ├── 快速开始
          ├── 开发最佳实践
          ├── 工具与 Skills
          ├── 人机协作
          └── 实践笔记
```

**你可以从当前的问题开始。** 比如同事已经做好一个版本，你只负责试用，就直接看[怎样验收和反馈](tools/chain.md#只验收不改代码)。想看 AI 之间怎样交接，可以打开[七个技能的配合图](tools/chain.md)。

---

## 遇到什么问题

<details>
<summary>按现在的麻烦找办法</summary>

| 我卡在哪里 | 下一步 |
|---|---|
| 刚装好开发助手，不知道下一步 | [先试一次搜索修复](start/README.md) |
| 已有自己的点子，想直接开工 | [准备项目](skills/project-start/config.md) |
| 反复跟 AI 解释同一件事 | [什么是 Skill，怎么用](tools/README.md) |
| 工具装了却用不了 | [查安装、项目设置和权限](tools/install.md#装完还要做什么) |
| AI 还没听明白就开始写了 | [先让它比较两种操作路径](tools/choose.md#动手前先试两条路) |
| 新功能可能影响老用户 | [画出影响，核对旧承诺](practices/README.md#加一个功能会动到哪里) |
| 同事做好了，想先验收 | [拿测试版本试一次，只留反馈草稿](tools/chain.md#只验收不改代码) |
| 换人后又得重讲一遍 | [交接一件事](collaboration/updates.md#换人交接卡) · [检查一批待办](tools/choose.md#这批任务现在能开工吗) |
| 程序报错、太慢或太复杂 | [把问题交给 AI 处理](practices/automation.md) |

[六份模板](templates.md) · [工具和技能](tools/README.md) · [真实经历](notes/README.md)

<a name="不知道选哪个把这段交给-ai"></a>

还没想好用什么工具？[让 AI 帮你选下一步](start/README.md#不知道选哪个把这段交给-ai)。

</details>

## 按问题看图

<details>
<summary>想理解开发流程，展开看图和例子</summary>

| 想弄清的事 | 看这里 |
|---|---|
| **准备** · 怎样从新项目开始？ | [开新项目和接手已有项目](skills/project-start/config.md) |
| **规划** · 做错方向怎么办？ | [从想法到交付，四次由人决定](skills/journey-review/references/SOP.md#完整开发流程) |
| **设计** · 两版除了颜色还有什么区别？ | [搜关键词，还是翻最近记录](practices/README.md#两条路怎么比) |
| **协作** · 谁提建议，谁能拍板？ | [人和 AI 怎么分工](collaboration/working-agreement.md#一张图看懂我们怎么配合) · [主 AI 怎样分配工作](skills/journey-review/references/SOP.md#谁负责什么) |
| **改代码** · 为什么不在正式版直接改？ | [分支、评审和合并](practices/delivery.md#为什么先开分支) |
| **等结果** · AI 还在做还是停了？ | [查看进度与恢复工作](practices/delivery.md#长任务去哪里看) |
| **省费用** · 什么时候值得分工？ | [比较做法和返工成本](practices/automation.md#什么时候值得分工) |
| **复盘** · 怎么把踩坑变成下一次的工具？ | [决定留笔记、做脚本还是写技能](notes/weekly/README.md#周五怎么整理) |

[七个技能怎么配合](tools/chain.md) · [同事能用我安装的技能吗](tools/chain.md#我装了技能同事也能用吗) · [五条常用指令](skills/journey-review/references/SOP.md#五条可以直接复制的指令)

</details>

<details>
<summary>想复用其他人的经验，查看工具和实践笔记</summary>

- [开发技能](tools/development.md) · [设计与办公](tools/workspace.md) · [飞书](tools/lark.md) · [营销工具](https://github.com/Shelly-footprint/marketing)（单独授权）
- [实战方法](practices/README.md) · [工具验证记录](tools/evidence.md) · [安装与试用](tools/install.md)

[真实经历](notes/README.md) · [周五如何判断效果](notes/weekly/README.md) · [协作约定如何更新](collaboration/updates.md) · [手册如何维护与试读](AGENTS.md)

</details>
