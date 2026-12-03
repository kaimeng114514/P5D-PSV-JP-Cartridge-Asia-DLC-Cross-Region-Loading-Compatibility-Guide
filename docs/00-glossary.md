# 名词解释（小白先看这页）

看不懂文档里的词？先对照这张表。

| 名词 | 解释 |
|---|---|
| **Vita / PSV** | PlayStation Vita 掌机 |
| **HENkaku / taiHEN** | Vita 的破解环境。装好破解后，才能在 `ux0:/tai/` 放插件 |
| **rePatch reLoaded** | 一个**插件**（文件是 `repatch_ex.skprx`）。它的作用是让游戏从内存卡上的文件夹读取文件，而不是从原游戏包里读。**本教程能用，全靠它** |
| **插件** | 一段被破解系统开机时加载的程序。Vita 上插件配置文件是 `ur0:/tai/config.txt` |
| **ux0:** | Vita 内存卡（记忆棒）的根目录。`ux0:/reAddcont` 就是内存卡根目录下的 `reAddcont` 文件夹 |
| **ur0:** | Vita 内置存储，放插件配置的地方（`ur0:/tai/config.txt`） |
| **Title ID / 标题 ID** | 每个游戏的唯一编号。日版 P5D 的编号是 **PCSG01030**，美版是 PCSE01275，亚洲/港版是 PCSH10109。**本教程的核心就是按编号放文件夹** |
| **DLC** | 追加下载内容（追加服装、歌曲等） |
| **addcont** | Vita 系统里 DLC 的官方叫法。`ux0:/addcont` 是官方 DLC 目录 |
| **reAddcont** | rePatch 插件专用的 DLC 目录，不是官方目录。本教程就靠它 |
| **ADDCONTDLCD00009** | 某个 DLC 的编号文件夹。P5D 的 DLC 文件夹都是 `ADDCONT` + `DLCDxxxxx` 这种格式 |
| **cpk** | 游戏/DLC 的数据包文件。`DLCD00009.cpk` 就是编号 9 的 DLC 数据包 |
| **解密 / 明文 CPK** | 正常购买的 DLC 是加密的；本教程要求 DLC 是**已解密**的。文件开头是 `CPK `（英文 CPK 加一个空格）就是解密好的 |
| **VitaShell** | Vita 上最常用的文件管理器，可以开 USB 或 FTP 把文件传进去 |
| **FTP** | 一种电脑和 Vita 之间传文件的方式，VitaShell 里可以开 |
| **USB 模式** | 用数据线把 Vita 连电脑，电脑上会多出一个盘符（比如 F 盘） |

## 一句话理解本教程

> 游戏的 DLC 本来要从官方加密目录读；我们用 rePatch 插件，
> **把 DLC 文件按「日版游戏编号」放好，游戏就能读到**，
> 所有关键就是三个东西：`ux0:/reAddcont/PCSG01030/` + `ADDCONTxxxxx` 文件夹 + 解密后的 cpk。
