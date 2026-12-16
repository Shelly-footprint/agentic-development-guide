# 开发技能怎么选

**第一次准备项目？** [交给 project-start 检查](../skills/project-start/config.md)。[按问题选其他技能](choose.md)。使用 Matt 工程技能时再[核对项目 setup](../start/README.md#用-matt-的工程技能时先做项目-setup)。

[工具首页](README.md) · [实际调用与验证](evidence.md) · [协作教程](../skills/journey-review/references/SOP.md)

[安装地址和试用方法](install.md) · [交接和产品验收](../practices/delivery.md)

## 我有一句需求，该叫谁来做

```text
「让人更容易找回收藏」
├ 连问题都没说清 → grilling
├ 核对旧决定 → grill-with-docs
├ 想先点一点看 → prototype
├ 体验定了 → to-spec 写需求
└ 范围定了 → to-tickets 拆任务
```

**为什么先问清楚？** 没有保存成功时，优化搜索也没用。已有产品先看一篇真实失败记录。若只有草稿权限，让 AI 参考格式写在对话里，不启动会自动发布的工具。

> 我想让收藏更好找。先读已有资料，区分「没存上」和「存了但搜不到」。每次只问一个材料解释不了的问题。先给一份不写文件的验证方案，不建待办。

找不到技能名也可直接说上面这句话。[安装和项目设置](install.md#装完还要做什么) · [两条找法的对照图](../practices/README.md#两条路怎么比)

点击名称可看来源。Matt 的链接固定在盘点的版本，安装整套请走安装页。末尾三个系统项目请先查当前 Codex，未确认单独下载地址。

前两组共 15 项列在原始盘点会话中。示例是你可以对 AI 说的话。部分任务还需要浏览器或账号。只有已明确允许改动时才执行写入。

有个想法，先试这句。

> 我想让人找回忘了标题的文章。请先画两种找法，告诉我最容易卡在哪。只给计划。

点开下面的分类，选一句符合自己任务的话。

## 想把开发和复测一起交给 AI

[agent-delivery 安装及实操](install.md#一条指令交给多个-ai) 将规划、交接、执行、独立验收和返修串在一起。下面保留原盘点分组。

[当前自研七项与适用边界](chain.md) · [实测证据](evidence.md#七个技能怎样验证)

## 自己装的 4 项

以下是首次盘点个人目录的历史分组，另有后续新增技能，见上方入口。

<details>
<summary>展开 4 个场景和指令</summary>

**点子很多，想先想清整个体验** · [`journey-review`](https://github.com/Shelly-footprint/agentic-development-guide/tree/main/skills/journey-review)

> 用 $journey-review 找出三条核心路径、谁会卡住、怎样低成本验证。只给计划。

**页面功能齐但重点不清** · [`unslop`](https://github.com/heydamir/unslop)

> 保留内容和现有风格，指出视线第一落点、按钮冲突和中文换行问题。先给调整理由。

**让浏览器真的点一遍** · [`playwright`](https://github.com/openai/skills/tree/main/skills/.curated/playwright)

> 在测试页填一份假资料，快速点两次保存，返回后查有几条。不要动真实账号。

**需要看桌面窗口，网页工具拍不到** · [`screenshot`](https://github.com/openai/skills/tree/main/skills/.curated/screenshot)

> 只截当前测试窗口，先避开通知和账号信息。图片只放本地。

</details>

## Matt Pocock 1.3.2 · 当前列出的 11 项

<details>
<summary>展开 11 个场景和指令</summary>

**核实一个可能影响方案的事实** · [`research`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/research/SKILL.md)

> 优先查一手材料，列证据、日期、仍需实测的地方。

**主意还没想透** · [`grilling`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/grilling/SKILL.md)

> 一次问我一个会改变决定的问题，告诉我两个选项的影响。

**大家对「完成」理解不同** · [`domain-modeling`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/domain-modeling/SKILL.md)

> 把保存、提交、完成、撤销分别用一个例子说清楚。

**不确定哪种操作顺序更好** · [`prototype`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/prototype/SKILL.md)

> 做一个可丢弃的小样，比较先预览和先填表，用假数据。

**改一个功能总影响其他地方** · [`codebase-design`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/codebase-design/SKILL.md)

> 用图说明数据经过哪里，指出可以单独改动的边界。

**要边写边证明修复有效** · [`tdd`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/tdd/SKILL.md)

> 先写一个会失败的重复提交测试，再修到它通过。

**故障偶发，猜不准原因** · [`diagnosing-bugs`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/diagnosing-bugs/SKILL.md)

> 列出最可能的三种原因，每个给一个能排除它的试验。

**已有改动，想找风险** · [`code-review`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/code-review/SKILL.md)

> 对照修改前的版本，按用户影响排序，附复现方法。

**同事即将接手一批修改** · [`pr`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/pr/SKILL.md)

> 写一份便于审查的改动说明，附修改前后、风险、测试与撤回方法。先不发布。

**有几步必须人扫码、登录或操作后台** · [`wizard`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/wizard/SKILL.md)

> 把只能我做的步骤写成分步向导，每步告诉我成功后看到什么。

**不同 AI 对项目约定理解不同** · [`writing-for-agents`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/writing-for-agents/SKILL.md)

> 把这段说明改成能核对的协作规则，保留例外和停止条件。

</details>

来源有[本仓库的 journey-review](../skills/journey-review/SKILL.md)、[unslop](https://github.com/heydamir/unslop)、[Matt Pocock 技能集](https://github.com/mattpocock/skills)以及本机 Playwright 与截图技能说明。

## 以下 31 项在本机有说明，本轮未直接列出

先说「检查当前能否调用，读一下用途与写入范围。不能直接调用就用普通话给我等价步骤」。带发布动作的技能要等确认后再执行。下面的名称可用于查找，不保证都是当前会话的按钮。

### 工程与任务编排

<details>
<summary>展开 11 个场景和指令</summary>

**不知道先用哪个技能** · [`ask-matt`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/ask-matt/SKILL.md)

> 根据现在的目标推荐一个最合适的技能，先别执行。

**新项目要配置工作流** · [`setup-matt-pocock-skills`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/setup-matt-pocock-skills/SKILL.md)

> 先检查待办放哪、有哪些标签和规范，列缺口。

**已有讨论需要澄清并留痕** · [`grill-with-docs`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/grill-with-docs/SKILL.md)

> 先查现有决定，逐题确认分歧，确认后再写决策。

**准备把讨论写成正式规格** · [`to-spec`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/to-spec/SKILL.md)

> 先说明会发到哪，给我看用户故事、验收入口和范围外事项。

**把规格拆成可独立验收的工作** · [`to-tickets`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/to-tickets/SKILL.md)

> 先列依赖和每项能演示什么，批准后再建任务。

**待办太多，需要去重和分流** · [`triage`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/triage/SKILL.md)

> 找重复、信息不足和已能开工的任务，先提供分类建议。

**大项目需要多轮决策** · [`wayfinder`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/wayfinder/SKILL.md)

> 画一张决定之间的依赖图，指出第一个要拍板的问题。

**单项需求已确认** · [`implement`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/implement/SKILL.md)

> 按已批准的工作卡做最小改动，附复现证据。

**按规格和多张工作卡实施** · [`implement-spec`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/implement-spec/SKILL.md)

> 先列哪些已解除依赖，只做已批准的第一项。

**想知道哪些地方难维护** · [`improve-codebase-architecture`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/improve-codebase-architecture/SKILL.md)

> 先给结构问题报告和收益，暂不重构。

**刚完成一轮开发** · [`retro`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/retro/SKILL.md)

> 保留一个值得复用的技巧和一个能避免的错误，附原因。

</details>

### 沟通、教学与交接

<details>
<summary>展开 5 个场景和指令</summary>

**想被追问漏洞** · [`grill-me`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/grill-me/SKILL.md)

> 扮演质疑者，先问我最可能推翻方案的一件事。

**换一个 AI 继续** · [`handoff`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/handoff/SKILL.md)

> 写明当前结果、证据、不能做什么和下一步。

**学新概念** · [`teach`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/teach/SKILL.md)

> 拿一个日常例子解释分支，再给我一道小练习。

**需要同事补信息** · [`to-questionnaire`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/to-questionnaire/SKILL.md)

> 把未定问题整理成五分钟能答完的问卷。

**解释没听懂** · [`wait-what`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/wait-what/SKILL.md)

> 换个说法，先讲对我有什么影响，再举例。

</details>

### 插件附带的专项技能

<details>
<summary>展开 3 个场景和指令</summary>

**在 Claude Code 防止误操作** · [`git-guardrails-claude-code`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/misc/git-guardrails-claude-code/SKILL.md)

> 先说明哪些 Git 操作会被限制，不改配置。

**TypeScript 测试数据难维护** · [`migrate-to-shoehorn`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/misc/migrate-to-shoehorn/SKILL.md)

> 选一个测试示范替换前后的差别，先评估依赖。

**准备编程练习** · [`scaffold-exercises`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/misc/scaffold-exercises/SKILL.md)

> 列出每道题的起点、提示、答案和验证办法。

</details>

### 标为开发中的尝试，先查适用环境

<details>
<summary>展开 9 个场景和指令</summary>

**考虑跨环境交接** · [`claude-handoff`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/in-progress/claude-handoff/SKILL.md)

> 先列转交范围，不启动后台任务。

**想把杂事交给助手** · [`ea`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/in-progress/ea/SKILL.md)

> 先解释会记住哪些内容，别写入个人资料。

**希望固定一个重复工作流** · [`loop-me`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/in-progress/loop-me/SKILL.md)

> 先问清触发条件、完成标准和停止条件。

**整理文档结构** · [`perfect-docs`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/in-progress/perfect-docs/SKILL.md)

> 按首次上手、深入学习和查阅拆分，标重复内容。

**约束 TypeScript 模块依赖** · [`setup-ts-deep-modules`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/in-progress/setup-ts-deep-modules/SKILL.md)

> 先画出不该互相引用的地方。

**设计重复执行的开发流程** · [`software-factory`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/in-progress/software-factory/SKILL.md)

> 列清任务、所需服务和失败后如何恢复。

**只有零碎记录** · [`writing-fragments`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/in-progress/writing-fragments/SKILL.md)

> 找出值得写的片段，先不写结论。

**要安排文章节奏** · [`writing-beats`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/in-progress/writing-beats/SKILL.md)

> 按读者理解的顺序排出几个关键转折。

**已有材料准备成稿** · [`writing-shape`](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/in-progress/writing-shape/SKILL.md)

> 每段只讲一个要点，先给结构。

</details>

### 本机系统目录额外 3 项

<details>
<summary>展开 3 个场景和指令</summary>

**想看命令行的运行状态** · `create-statusline`

> 说明可显示哪些状态和需要改什么。

**想调整 Codex 配置** · `match-settings-to-the-task`

> 先列现状、影响、还原方法，不直接改设置。

**需要只读检查** · `review-agent`

> 只找会影响结果的错误，附复现证据。

</details>
