# WorkBuddy 连接器草稿

这个目录不是已经通过开放平台校验的连接器。不要上传，也不要上架。

官方包需要 `connector-meta.json`、`cli.json` 或 `mcp.json`、图标和技能。字段以 https://open.workbuddy.cn/docs/connector 当前文本和官方校验器为准。本次没有拿到校验器的通过结果，所以这里不放一份看起来像成品的配置。

可以使用的本机入口已经存在：

```bat
D:\AI-Studio\studio.cmd diagnose
```

建议的连接器形态是 CLI，不是远程 MCP。AI-Studio 不监听端口。Windows 命令使用上面的 `studio.cmd`。状态检查可以是同一条命令，退出码 0 视为进程可运行。

校验通过之前，WorkBuddy 侧只上传 `..\skill`。
