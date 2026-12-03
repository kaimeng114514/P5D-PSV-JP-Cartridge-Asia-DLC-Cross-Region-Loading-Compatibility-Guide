# P5D PSV 日版卡带读取其它区域 DLC —— 兼容性研究指南

讲述如何让 **PS Vita 日版卡带《Persona 5 Dancing in Starlight》（PCSG01030）**
读取**其它区域（亚洲版 / 美版）**的 P5D DLC，并记录原理、验证方法和注意事项。

> 实测结果：**成功**。
> 日版卡带运行后可以直接加载放好的其它区域 DLC，无需改机内授权、无需替换 2GB 本体数据。

## 结论速览

1. 需要 **rePatch reLoaded** 插件（`repatch_ex.skprx`），它原生支持 `ux0:/reAddcont/` DLC 重定向。
2. DLC 按 **运行中游戏的 Title ID** 存放：日版 P5D 就是 `ux0:/reAddcont/PCSG01030/`。
3. DLC 文件夹保持原始命名：`ADDCONTDLCD00009/`、`ADDCONTDLCD00010/` …… 内含解密后的 `DLCDxxxxx.cpk`。
4. 关键前提：**cpk 必须是解密状态**（文件头为 `CPK `），rePatch 才能在无对应授权的情况下直接读取。
5. 重启游戏即可，DLC 出现在游戏内商店 / 内容菜单中。

## 快速步骤

```
ux0:/reAddcont/PCSG01030/            <- 日版 P5D 的 Title ID
├── ADDCONTDLCD00009/
│   ├── DLCD00009.cpk                <- 必须是解密 CPK（文件头 43 50 4B 20）
│   └── sce_sys/ (param.sfo 等，可选)
├── ADDCONTDLCD00010/
...
```

1. 准备一份**已解密的 P5D 其它区域 DLC**（目录结构如上，文件夹名 `ADDCONTDLCDxxxxx`）。
2. 用 `tools/check_dlc.py` 检查 cpk 是否都是明文 `CPK ` 头。
3. 把 DLC 文件夹整体放进 `ux0:/reAddcont/PCSG01030/`。
4. 完全重启游戏（卡带 PCSG01030），查看 DLC 服装 / 曲目是否出现。
5. 如果同时想保留原来的区域（港版/美版）游戏可读，复制一份到对应 Title ID 目录即可（占双倍空间）。

## 文档

- [docs/01-principle.md](docs/01-principle.md)：rePatch DLC 重定向原理（源码级）
- [docs/02-dlc-analysis.md](docs/02-dlc-analysis.md)：DLC 包结构、content id 与解密状态分析
- [docs/03-guide.md](docs/03-guide.md)：完整操作步骤（FTP / USB 两种方式）
- [docs/04-faq.md](docs/04-faq.md)：常见问题与排查
- [tools/check_dlc.py](tools/check_dlc.py)：DLC 目录检查工具（CPK 文件头 + param.sfo 解析）

## 环境

- PS Vita（HENkaku / taiHEN）
- rePatch reLoaded（`repatch_ex.skprx`，官方说明支持 3.60–3.68 及更高）
- NoNpDrm 可选（本方法对**已解密** DLC 不需要授权文件；未解密 DLC 仍需先解密）
- 游戏：日版卡带 PCSG01030 + 官方更新 1.03

## 免责声明

本仓库仅为兼容性研究记录，不包含任何游戏本体或 DLC 数据，不鼓励盗版。
请使用自己合法拥有的游戏与 DLC 数据。
