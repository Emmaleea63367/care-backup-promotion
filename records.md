# 卷备份与接班观察
同一模拟账套有交接记录卷和待办队列卷。边界记录中的两份卷引用必须作为一组。全量的 `parent` 是 null，增量引用同一卷的父版本。每卷按父链依赖所有列出的内容块。块键是解码 `hex` 后的 SHA-256，校验并不说明安全出处。完备的血缘中每个卷版本须有可信决定。完整性记录对同类型和引用使用修订号，`untrusted` 的块或版本使依赖它的候选不可接班。
`committed_through` 是全账套已确认的交接事项序号。原环境最后已确认的序号与候选边界之差可指明已知缺口。接班后 `journal` 的事项序号继续使用原账套序号空间。动作回报以环境、代次和请求匹配。`mount.verified` 是验读端对所列卷的只读观察。写入权只由 `authority` 确认，`write=false` 表示已无可用写入权。由回收端确认的 `held_entries` 是仍单独保存在隔离区的接班后事项。

对端操作与随请求提供的业务键如下。完整请求还带有交换协议的 id。

- `load-readonly` 对应 `checkpoint`、`generation`、`versions`。
- `promote-writer` 对应 `checkpoint`、`generation`、`previous_generation`。
- `freeze-writer` 对应 `generation`。
- `preserve-journal` 对应 `generation`、`entries`。
