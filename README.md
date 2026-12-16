# 第一次用 AI 开发，先让它修好一个网页

收藏了一篇文章，只记得里面写过「海边」，忘了标题就搜不到。你把问题交给 AI，它修一个副本，你来验证结果。

## [开始练习 · 复制一段话给 AI](start/README.md)

不用下载文件，AI 打不开私有仓库也能做。练完再把同一个方法用到自己的点子上。

<details>
<summary>想用现成的练习文件？怎么交给 AI？</summary>

**AI 说没权限、看到 404，或者聊天里不能加附件？** 直接复制练习页的整段文字。你自己也打不开练习页时，请分享人把那段话发来即可。无需发密码或公开仓库。

**想用现成的网页**，在电脑上按这三步做。

1. 打开[仓库首页](https://github.com/Shelly-footprint/agentic-development-guide)，在文件列表上方点绿色 **Code → Download ZIP**。把下载的压缩包解压。
2. 在解压出来的文件夹里找到 `start`。用电脑上的开发助手时，新建并打开一个空文件夹，把 `start` 复制进去。用聊天窗口时，点附件按钮，只选 `start` 里的 `exercise.html`。
3. 发练习文字前，先问「请从文件逐字读出《周末散步》的正文」。原文有「第一班渡船」。读不到文件也可以直接做文字版。

**AI 已经能读这个私有仓库？** 可以复制[练习原件的链接](https://github.com/Shelly-footprint/agentic-development-guide/blob/main/start/exercise.html)发给它，请它只取这一个文件到练习文件夹，再按第 3 步核对。

</details>

---

## 遇到什么问题

<details>
<summary>已经在做项目，按现在的麻烦找办法</summary>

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

### 不知道选哪个？把这段交给 AI

```text
我想解决的问题是……
先找出我卡在哪一步。
如果能读到我提供的材料，
请从中找适合的办法。
没材料也给我能做的第一步。
优先用现有能力，能直接做
就不增加工具。读不到资料
请说明，不要假装用过技能。
先说明需要我决定的事，
在授权范围内动手并验证。
最后给我一个能亲自试的结果。
```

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

### 一条经验怎样变成 AI 能用的工具

换人时总要重讲背景。先留一份[有实际结果的交接示例](practices/delivery.md#怎么让下一位-ai-接手)，反复漏掉授权和版本，再把这些判断交给[交接技能](tools/choose.md#让下一位接着做)。下次换人，看他能不能不翻聊天就说出第一步和不能做的事。

[真实经历](notes/README.md) · [周五如何判断效果](notes/weekly/README.md) · [协作约定如何更新](collaboration/updates.md) · [手册如何维护与试读](AGENTS.md)

</details>
