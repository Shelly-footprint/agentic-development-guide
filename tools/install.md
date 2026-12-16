# 看到一个 Skill，怎么用起来？

[帮我准备项目](../skills/project-start/config.md) · [按问题挑一个](choose.md) · [回到首页](../README.md)

**先把下面这句和你想用的链接一起给 Codex。** 不用自己开终端。Skill 是给 AI 的一套办事步骤。

> 请先检查我有没有装过这个技能，能不能直接用。缺少时核对下面的来源和它会做什么，确认是我指定的技能再帮我安装。已有同名不要覆盖。用一个不改文件、不发消息的小例子验证，再告诉我下次怎么叫它。需要登录时告诉我在哪里点。

[了解它们的分工和来历](chain.md)。旧项目若定义了自己的 to-agent-task，请保留原文件，通用版只用于补充检查。

## 装完还要做什么？

**安装让 AI 拿到方法，项目设置让它知道在这里按什么规则做。** 最后用一件小事检验。

```text
装过，为什么还不能用？
  ├ 清单里找不到
  │  查安装位置和当前客户端
  ├ 找到，却不知待办放哪
  │  查项目设置（setup）
  ├ 知道放哪，读不到仓库
  │  你核对账号与访问范围
  └ 都正常
     用一条假反馈只读试跑
```

> 我装过技能，但不知道它能不能用。请用「搜不到正文里的海边」演练，告诉我会先查哪里、按哪个项目约定处理、怎么知道修好了。指出你实际读到的依据。没读到就说缺什么，先不写文件、不建单、不重装。

**通过示例**　AI 能指出现有待办入口，先查重，给出修前搜不到、修后正文和原标题都能搜到的验法。只说「安装成功」还不够。

- **本仓库七个技能**　不用另跑项目 setup。请 AI 查实际清单，再用一条假任务试一次。只显示名字还不够。
- **Matt 工程技能**　安装后每个项目先检查一次 [setup 三项](#用-matt-的工程技能时先做项目-setup)。先读配置再补缺项。已有项目不重复初始化。
- **需要账号的工具**　AI 先只读试指定样本。遇到登录或权限选择，由本人操作，完成后 AI 重试原动作。装技能不会自动获得账号权限。

[先试一次离线练习](../start/README.md) · [让 AI 检查已有项目](#已有项目想让-ai-先查一遍)

## 本仓库的七个技能

点名字能看到完整文件夹。私有仓库需要读取权限。给其他人用时，只分享有权分享的文件。可以把整个技能文件夹交给对方，无需开放整本手册。

- [product-evolution](https://github.com/Shelly-footprint/agentic-development-guide/tree/main/skills/product-evolution)　**原产品有新要求**。试说「增加分享，保留游客收藏，先查影响，不动文件」。
- [portable-to-agent-task](https://github.com/Shelly-footprint/agentic-development-guide/tree/main/skills/portable-to-agent-task)　**一批任务能否交接**。试说「只预演这批任务，旧版本不得派工」。脚本用 Python 3 标准库，缺少时只能人工逐项核对。
- [project-start](../skills/project-start/config.md)　**项目准备**。试说「用 project-start 只读检查这个空白项目，先跳过 GitHub」。[完整文件夹](https://github.com/Shelly-footprint/agentic-development-guide/tree/main/skills/project-start)
- [journey-review](https://github.com/Shelly-footprint/agentic-development-guide/tree/main/skills/journey-review)　**动手前评计划**。试说「用 $journey-review 比较两种找回文章的办法。只给计划。」
- [issue-context-pack](https://github.com/Shelly-footprint/agentic-development-guide/tree/main/skills/issue-context-pack)　**换人前做交接**。试说「用 $issue-context-pack 把我附的待办整理给下一位 AI。没有批准的标出来，只给草稿。」
- [product-acceptance](https://github.com/Shelly-footprint/agentic-development-guide/tree/main/skills/product-acceptance)　**做完后验体验**。试说「用 $product-acceptance 看这张首页截图。告诉我新手怎么开始，哪些还得实际点一下才知道。」
- [agent-delivery](https://github.com/Shelly-footprint/agentic-development-guide/tree/main/skills/agent-delivery)　**把一件事交付到底**。主 Agent 规划，DSH 执行，另一位 AI 独立验收。安装技能不会自动开通 DSH 或后台服务。

**Codex 用户想一次装好七项，复制下面一段。只需一项时保留对应路径即可。**

> 请用 $skill-installer 从 GitHub 的 Shelly-footprint/agentic-development-guide 仓库 main 分支安装 skills/product-evolution、skills/portable-to-agent-task、skills/project-start、skills/journey-review、skills/issue-context-pack、skills/product-acceptance 和 skills/agent-delivery。跳过已装的，保留整个目录。打不开私有仓库请说清缺哪种访问，不要让我把密码贴出来。安装后逐一核对。

下一轮输入 $ 看有没有出现。没刷新就新开会话再查。看得到名字后还要做上面的小练习。打不开私有仓库时，也可把已经下载的完整目录交给 AI，核对后放到个人技能目录。安装器提示 404 时，让 AI 先核对地址和读取权限。能通过已授权连接器读取时，逐文件核对本地副本，保留文件夹结构再安装。不要公开仓库或粘贴令牌。

无需安装就想先试？[复制验收和交接指令](../practices/delivery.md)，把技能名换成具体要求。

## 一条指令交给多个 AI

**先练习派工，暂不调用 DSH。** DSH 是这里用来接手执行的另一个 AI 工具。只想看看怎么交接，可以不装它。提供[练习](../start/README.md)里的原版 before.html，保留上次已通过的 work.html。

```text
上次的原版 → 留作对照
          └→ 新建练习目录
             ├ 原版（只读）
             └ 未修的工作副本
上次的修复版 → 留在原处
```

```text
用 $agent-delivery 预演派工。
只读我给的 before.html。
在全新临时目录把它复制两次，
一份叫 before.html，
一份叫 work.html。
原目录里的成果不要动。
先用浏览器确认这两个新文件
搜海边都失败，搜厨房都成功。
任一不符或无法验证就停下。
只准备交接包，不运行 DSH。
列出文件、谁来验、何时停。
不上传、不发布。
```

只应看到必要的练习文件和任务说明。如果出现私人记录、账号或真实项目资料，先让 AI 缩小范围。

**准备好实际运行时再发第二段。** 这一步会让 DSH 使用现有账号，可能消耗额度。缺少登录时由本人操作。需要额外付费或扩大权限时让 AI 先说明影响。

```text
用 $agent-delivery
只用刚才预演的新目录。
先核对两个文件都还没修。
只把这两份虚构网页和任务说明
交给已授权的 DSH。
只改工作副本 work.html。
搜海边、厨房各一篇，
抽查薄荷只命中《窗台上的春天》，
火星零篇有提示，清空三篇。
before.html 保持原样。
用现有服务，最多两轮，
不新购服务、不发布。
请另一个 AI 独立验收。
漏测就交回 DSH 返修再验。
给我能打开的结果、未测项
和私人费用回执。
```

**最后你只试一步。** 打开 AI 交回的这次验收副本，别打开上次已通过的文件。搜「海边」，应看到《周末散步》。中间的派工和复验由主 Agent 继续。只交计划或说「已派工」不算验收通过。当前会话停下后不会自行排队运行。

[主 Agent 的操作步骤](../skills/agent-delivery/SKILL.md) · [运行和费用核对](../skills/agent-delivery/references/run.md)

## Matt 的技能怎么选

[整套安装入口](https://github.com/mattpocock/skills#installation-30-second-setup) · [逐项查看来源和例句](development.md)

> 请按 https://github.com/mattpocock/skills 的 Codex 安装说明检查插件。已经有插件就不要再装一份。列出能直接调用的、只有说明文件的和缺少的。选一个不写入的需求澄清例子试用，先别改项目配置。

用一件事串起来。你说「资料总找不到」，从这里选当前需要的一步。

1. **先问清楚**　[grilling](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/grilling/SKILL.md) 追问「从没存成功，还是忘了标题？」。[grill-with-docs](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/grill-with-docs/SKILL.md) 还会结合 [domain-modeling](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/domain-modeling/SKILL.md) 整理术语和决定。只想聊时先别让它写文档。
2. **先看体验**　[research](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/research/SKILL.md) 查证据，[prototype](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/prototype/SKILL.md) 试两条路径。请另一位 AI 挑战最关键的假设。
3. **确认后写清楚**　[setup-matt-pocock-skills](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/setup-matt-pocock-skills/SKILL.md) 约定待办放在哪里。[to-spec](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/to-spec/SKILL.md) 把决定写成需求说明。[to-tickets](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/to-tickets/SKILL.md) 拆成有先后顺序的任务。平时说的「转 Issue」在本机这版对应 to-tickets。两者可能直接发布，只要草稿就参考[模板](../templates.md)。
4. **交接和开发**　用本手册的交接包。做新行为用 [tdd](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/tdd/SKILL.md) 先写能验证结果的测试。出错用 [diagnosing-bugs](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/diagnosing-bugs/SKILL.md) 找原因。反馈太多用 [triage](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/triage/SKILL.md) 分清优先级。
5. **复核和交付**　[code-review](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/code-review/SKILL.md) 查代码风险，另做产品验收。[pr](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/pr/SKILL.md) 帮忙提交改动供评审，先确认允许发布。[handoff](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/handoff/SKILL.md) 留下接力信息，[retro](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/retro/SKILL.md) 回顾实践。

本机盘点版本 1.3.2。grill-with-docs、to-spec、to-tickets 在本机有文件，本次会话未直接列出。不能凭文件存在说已运行。上面的链接按本机版本定位，换版本先看实际名称。

## 用 Matt 的工程技能时，先做项目 setup

[想知道为什么要开分支](../practices/delivery.md#为什么先开分支)

安装让 AI 拿到工具。setup 告诉它这一个项目在哪里记待办、怎么标状态、去哪里读决定。换项目要重新检查。已有配置先复用。

> 请核对这个项目是否已经按 [Matt 的 setup](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/setup-matt-pocock-skills/SKILL.md) 准备过。先查实际项目规则、待办位置、已有标签、术语和决定目录。列出现状、冲突、建议、会改哪些文件和线上内容。已经齐全就跳过。没找到技能就先核对[安装来源](https://github.com/mattpocock/skills)，不重复安装。这一步只读。

**你只要确认三个结果。** 自己练习可在本地记待办，团队已有 GitHub 就沿用。用反馈分类时沿用已有标签，没有约定再看建议的五个默认标签。小项目先用一处术语表和决定记录。若不使用分类能力，不为练习强建标签。

> 我确认你刚才列出的本地文件范围。请用 setup-matt-pocock-skills 完成这部分配置，先备份将改的文件，保留已有约定。无法直接调用就按核实过的说明完成等价步骤。不要创建线上标签或发帖。完成后重读，拿一条模拟反馈告诉我会放哪、用哪个状态、按哪条规则验收。

需要线上改动时，让 AI 先给出目标、现状、缺项和影响。由仓库负责人确认具体范围后再补缺项并回读。未经允许不要发测试 Issue。参考 [Matt 官方安装与项目准备](https://github.com/mattpocock/skills) 和 [Codex 技能说明](https://developers.openai.com/codex/skills/)。

**演练一次（虚构）。** 收到「搜不到海边」的反馈，AI 能说出「先查有没有同一条待办，按本项目约定分类，依据搜索需求复测标题和正文」。只读演练时 GitHub 上不应多出任务。说不出依据就补缺失的约定，别重复安装。

## 已有项目，想让 AI 先查一遍

**你要给什么？** 在本地开发助手里打开实际项目。加入团队时，再给团队确认的仓库链接和一条待办。先让 AI 核对项目归属，防止它改到同名旧项目。不要把真实项目放入练习目录。

> 只读检查我选定的项目。只有拿到手册且获准查看本机配置时，才用手册的 start/check.py 检查，--project 指向实际项目。读不到脚本就手动核对。告诉我所在目录是不是实际代码库、远端和待办是否属于同一个项目、有没有旧入口、已有规则和未完成改动。不要上传原始配置。列出今天能做的第一件事和只有我能决定的部分。

检查结果只说明发现了哪些文件。看不到某个工具，先试手上的任务。需要它时，再查当前会话能否调用。

**要比较方案和交接执行时，分两次说。**

> 我收藏文章后常常找不到。先检查真实材料，比较两种不同走法，指出最可能想错的一点。用假数据给我看最低成本的体验。另请一位 AI 挑错。先不接后台、不发布。让我只决定先试哪条路。

选定后，交给 AI 继续。涉及范围、数据、费用或公开发布的决定由你确认。

> 按刚才确认的路径，只做第一个能独立演示的结果。查旧待办，写清需求和不做的事。用交接包安排执行，自测后换人按原要求复测。给我能打开的结果、未测项和一步亲测方法。已有授权的长任务在原待办更新同一条进度，没授权就只在这里给我看。不要合并或上线。

[看交接与验收示例](../practices/delivery.md) · [把同事的建议交给 AI 直接办](../practices/automation.md) · [用另一个 AI 复测](#一条指令交给多个-ai)

<details>
<summary>给 AI 的脚本说明与故障处理</summary>

[check.py](../start/check.py) 只用 Python 3 标准库。在手册根目录运行，示例里的点代表当前目录。检查其他项目时替换成它的完整路径。默认只读，可能查看项目及本机常用的配置目录。不会登录、联网或修改项目设置。

```sh
python3 start/check.py \
  --project .
```

诊断同名技能或加载问题时再加 `--details`，逐项查看文件和项目规则。没有配置的项目也可以先做本地样例。

只想准备练习时，用下面这条。它会在手册旁新建 `practice`，生成两份相同的网页和一份任务说明。目录已存在就另起一个名字，保留原件。此时跳过环境盘点。由 AI 继续做修复和复测。

```sh
python3 start/check.py \
  --practice ../practice
```

</details>

## 其他技能去哪里找

- [unslop](https://github.com/heydamir/unslop) 改善界面细节。[Playwright](https://github.com/openai/skills/tree/main/skills/.curated/playwright) 让浏览器实际走流程。[screenshot](https://github.com/openai/skills/tree/main/skills/.curated/screenshot) 留下屏幕证据。把对应链接和页首指令一起发给 AI。
- [飞书官方项目](https://github.com/larksuite/cli) 提供配套工具和安装说明。先确认账号和范围，试读一条自己的资料即可。[按场景找飞书技能](lark.md)
- [OpenAI 技能库](https://github.com/openai/skills) · [技能使用说明](https://developers.openai.com/codex/skills/)。系统内置项先查本机。[设计与办公](workspace.md)里的插件随客户端和账号变化，无法确认独立 GitHub 地址的，请在插件目录里按名称找，先确认权限和费用。

> 请查当前客户端里的 Google Drive 插件。能用就只读我指定的文件标题。找不到就告诉我安装入口，别代我扩大权限。
