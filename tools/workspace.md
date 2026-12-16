# 设计、资料和办公场景

**拿一份样本就能开始。** 先选你能分享的文件。请 AI 在副本上交付一个能打开的样例并回读核对。你确认内容和收件范围后再替换原件或发送。

[安装地址与试用指令](install.md) · [产品验收与任务交接](../practices/delivery.md)

[工具首页](README.md) · [飞书](lark.md) · [实际使用记录](evidence.md)

本轮列出的 33 个技能名称，按来源分组。能看到说明不代表已登录服务或有编辑权限。使用外部资料前确认可访问范围，先读再改。涉及发布、上传、费用或改原件时讲清目标。

手里有一份长文档，先试这句。

> 只读我附的文件。用三句话说清它解决什么问题、有哪些证据、还要我决定什么。给出处，不改原件。

## 想让别人看懂，先说他要做什么

```text
同一份试用记录
├ 想找原话 → 文档里标出处
├ 想比较结果 → 表格按人列证据
├ 想选一条路 → 画两版操作路径
└ 想请人拍板 → 一页写清取舍
```

**给 AI 的一句话**　复制下面这段，附上获准使用的记录。

> 请在副本里把两版试用整理成一页。画出两条路径，在各自卡住的地方标原因和原文出处。区分独立完成、求助后完成、没测过。最后给一个需要我决定的取舍。缺证据处留空，不改原件、不外发。

只写「A 比 B 好」时，请它补一位试用者的完整经过。看不出第一下点哪、哪里停下，就还不能确定该改什么。

[文档与数据](#文档与数据) · [云端资料](#google-drive-系列) · [创作与展示](#创作与展示) · [示例对照图](../practices/README.md#两条路怎么比)

## Codex 系统技能

<details>
<summary>展开 4 个场景和指令</summary>

**需要原创示意图或改已有图片** · `imagegen`

> 给我一张桌面整理前后的说明图，保持桌子与光线一致。

**要核对 OpenAI 接口或功能** · `openai-docs`

> 只查官方说明，列我关心的限制和依据。

**一个流程重复做且容易漏步骤** · `skill-creator`

> 把这份验收方法整理成通用技能，用新案例试一遍。

**发现别人分享的技能想装** · `skill-installer`

> 先核对作者、来源、同名冲突和写入位置，告诉我装完怎样验证。

</details>

## 文档与数据

<details>
<summary>展开 6 个场景和指令</summary>

**要一份可继续编辑的正式文档** · `documents`

> 把访谈整理成两页报告，分开事实和推断，检查分页。

**材料是 PDF，可能有表格和图片** · `pdf`

> 找出交付日期和限制，附页码，扫描不清就标出来。

**分析反馈或建立预算表** · `spreadsheets`

> 按周汇总问题数量，保留公式，用两条样例验算。

**要处理正在打开的 Excel 工作簿** · `excel-live-control`

> 先确认当前工作簿和工作表，只查找异常值，不写入。

**要开评审会** · `presentations`

> 做五页讲解，第一页讲需要决定什么，最后一页列风险。

**反复制作同一类成果** · `template-creator`

> 把这份周报整理成可重复填写的模板，样例用假数据。

</details>

## Google Drive 系列

<details>
<summary>展开 5 个场景和指令</summary>

**忘了文件在哪** · `google-drive`

> 在我指定的文件夹找最新版，列标题与日期，不移动文件。

**多人维护一份文档** · `google-docs`

> 只对照指定段落提出修改建议，保留原图表。

**想知道还有哪些讨论没解决** · `google-drive-comments`

> 按主题归纳未解决意见，先不回复或标完成。

**团队在线表格需要分析** · `google-sheets`

> 从指定表找出重复行，告诉我判断依据，先不删。

**已有团队演示文稿** · `google-slides`

> 沿用原有结构，先列需要调整的三页及理由。

</details>

## Pages 与共享空间

<details>
<summary>展开 5 个场景和指令</summary>

**把零散讨论整理成一页** · `write-page`

> 先给一页摘要，分已确认、待确认、下一步。

**共享空间找不到入口** · `organize-space`

> 画出现有目录和建议结构，先不要移动。

**资料更新了，需要查哪些页面过期** · `maintain-space`

> 对照新证据，列出过期段落和替换建议。

**有人在页面里提问** · `page-comments`

> 按原文和评论起草答复，先别发送。

**检查定期更新是否重复** · `manage-schedules`

> 列当前安排、重复项和影响，先不改频率。

</details>

## 创作与展示

<details>
<summary>展开 9 个场景和指令</summary>

**静态文字难以比较几种选择** · `visualize`

> 把三种定价假设做成可调整的对比图，显示公式和假设。

**需要从演示视频复盘体验** · `video-understanding`

> 按时间点整理用户的实际点击和卡住的地方，不猜心理。

**希望稿件更像自己说话** · `write-like-me`

> 按我提供的两个样例重写，保留事实，删掉空话。

**要做可浏览的网站** · `sites`

> 先在本地或草稿中做一页说明，分享前确认谁能看。

**想保留原站再比较另一版** · `sites-remix`

> 先说清怎样保护原版，再做单独副本，不覆盖原站。

**已有品牌视觉要求** · `canva-apply-brand`

> 根据授权样例归纳颜色和字体，列出哪些元素该统一。

**制作社交图文** · `canva-instagram-post`

> 把三条技巧排成可编辑轮播图，保留来源。

**同一主题需要多份素材** · `canva-social-media-campaign`

> 围绕一次活动列三种尺寸的文案和图稿，先不发布。

**为视频制作封面** · `canva-thumbnail-maker`

> 根据授权画面做两个标题方向，手机缩略图也要读得清。

</details>

## 扩展与个性化

<details>
<summary>展开 4 个场景和指令</summary>

**缺一个外部服务的连接** · `plugin-management`

> 先看有没有已装插件能完成，说明授权范围和替代办法。

**查看当前可选的桌面伙伴** · `pets`

> 列有哪些可选项，先不切换。

**制作原创桌面伙伴** · `create-pet`

> 先设计一只原创的小动物，说明生成和启用分几步。

**修改已有的桌面伙伴** · `update-pet`

> 检查哪些动作要更新，保留原版备份。

</details>

## 另外找到 20 份随包模板

它们是内容和排版参考，未计入可直接使用的技能。可以说「如果能找到项目启动会模板，先给我看看结构。没有就用普通文档完成」。

- 项目与协作有 project-kickoff、project-tracker、team-alignment、operating-calendar、operating-review、system-design。
- 数据与业务有 analytics-dashboard、business-review、experiment-analysis、market-trends-report、sales-pipeline、strategy-memorandum。
- 专项文稿有 financial-budget、investment-committee-memo、legal-memorandum、three-statement-forecast。使用模板不代表内容经过专业审核。
- 版式有 design-report、minimal-letterhead、simple-dark-mode、simple-light-mode。

本机文件夹名统一以 artifact-template- 开头。
