# 完整操作步骤

## 前置条件

- HENkaku / taiHEN 环境
- `ur0:/tai/config.txt` 的 `*KERNEL` 段中有 `repatch_ex.skprx`
  （即 rePatch reLoaded，带 reAddcont 支持）
- 日版卡带 PCSG01030 + 官方更新 1.03
- 一份**已解密**的其它区域 P5D DLC 解包（59 个 `ADDCONTDLCDxxxxx` 文件夹）

## 步骤 A：检查 DLC 是否可用

在电脑上对 DLC 目录运行：

```
python tools/check_dlc.py "<DLC目录>" 
```

要求：
- 所有 `DLCDxxxxx.cpk` 文件头为 `43 50 4B 20`
- 每个 `ADDCONTDLCDxxxxx/` 里存在对应的 cpk

## 步骤 B：传输到 Vita

### 方式 1：USB（VitaShell）

1. Vita 打开 VitaShell，按 Select 切到 USB 模式
2. 电脑上把 DLC 文件夹整体复制到：

```
<U盘>/reAddcont/PCSG01030/
```

即最终结构：`ux0:/reAddcont/PCSG01030/ADDCONTDLCD00009/...`

### 方式 2：FTP（VitaShell 的 FTP）

1. Vita 打开 FTP，记下 IP:端口
2. 电脑上传：

```
ftp://<IP>:<端口>/ux0:/reAddcont/PCSG01030/
```

如果目标目录不存在，先在 `ux0:/reAddcont/` 下新建 `PCSG01030`。
也可用 FTP 的 `RNFR/RNTO` 直接把已有的其它区域目录改名为 `PCSG01030`（瞬间完成）。

## 步骤 C：验证

```
ux0:/reAddcont/PCSG01030/
├── ADDCONTDLCD00009/
├── ADDCONTDLCD00010/
... （共 59 个）
```

每个文件夹里有对应 `DLCDxxxxx.cpk`。

## 步骤 D：运行游戏

1. 完全退出并重启游戏（不要只回标题画面）
2. 进入 DLC 相关菜单（商店 / 服装 / 曲目），确认内容出现

## 回退

- 想恢复原区域：把 `ux0:/reAddcont/PCSG01030` 改回原目录名即可。
- 删除该目录也不会影响游戏本体和存档。

## 双区域共存

如果同一台机器上还要让其它区域版本读取同一批 DLC：

```
ux0:/reAddcont/PCSG01030/   <- 日版卡带用（复制一份）
ux0:/reAddcont/PCSH10109/   <- 亚洲版用（原目录）
```

代价是 DLC 数据占两份空间（约 2.4 GB × 2）。
