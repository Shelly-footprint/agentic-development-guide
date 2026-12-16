# 给 AI 的输入样例

用户不填表。AI 从可信来源提取下面的字段。此例全为虚构，首次预演会因没有已确认版本停下。只在私有临时目录使用，输出内含任务正文。

**你只需核对一句话。** 我同意的那项工作，还是现在准备做的这一项吗？

```text
例子里要让收藏也能搜正文
        ↓
查旧单，已有的就沿用
        ↓
核对已同意的内容和版本
├ 缺少记录 → 留草稿，等确认
└ 吻合 → 再查依赖和权限
```

> 请只用下面的假数据预演。告诉我哪一步停了、缺什么证据。不要替我批准，不发待办，也不派工。

<details>
<summary>给 AI 的完整输入与检查方法（保留长版本号，可整段复制）</summary>

```json
{
  "repo": "example/reading",
  "head": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "existing": {"find-text": null},
  "approval": {},
  "verified": {},
  "tasks": [{
    "key": "find-text",
    "repo": "example/reading",
    "base": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
    "kind": "leaf",
    "title": "按正文找回收藏",
    "goal": "记得正文时也能找回原文",
    "body": "以前只搜标题",
    "paths": ["src/search.js"],
    "exclude": "不改存储",
    "depends": [],
    "acceptance": "搜索正文命中一篇，标题仍可找",
    "recovery": "空结果清除后恢复列表",
    "checks": "用三篇假文章验证"
  }]
}
```

- key 是稳定的工作编号，改标题不换编号。existing 按编号记已查证的旧单链接或编号，确实没有才填 null，漏项阻塞。依赖写入 depends。verified 每个依赖对应 repo、head 和 evidence，必须有目标版本里的交付证据。
- approval 按编号保存原先确认的任务指纹。用 digest 对当时确认的完整任务对象计算，改一项需重新核对。指纹只比较内容，不证明真实授权。严禁为通过检查把本次输出复制为批准。发布的额外文字或外部变更也要重新核实。
- hold 先解决原因，已有单优先复用。review 表示可供最终核对，不能替代在线查重、语义审查和实际许可。退出码 0 表示全批可复核，2 表示有暂缓项，其他表示输入失败。脚本不会执行 checks，不能当作命令运行。

</details>
