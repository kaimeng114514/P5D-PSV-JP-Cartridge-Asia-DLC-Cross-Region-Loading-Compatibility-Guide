# P5D PSV 日版卡带读取港版 DLC —— 完整教程

用 **PS Vita 日版卡带《Persona 5 Dancing in Starlight》（Title ID：PCSG01030）**
读取**港版（亚洲版，PCSH10109）的 P5D DLC**。

> **范围说明：** 本教程实测对象是「日版卡带 + 港版 DLC」。
> 其它区域（如美版）**尚未实测**，理论上同样适用——
> 原理完全相同，只需把 DLC 放到对应区域游戏自己的 Title ID 目录下即可。

> **实测结果：日版卡带读取港版 DLC 成功。**
> 不用改授权、不用替换 2GB 本体数据、不碰存档；只要把 DLC 文件按正确结构放到内存卡，
> 日版卡带进游戏就能直接读。

**这篇文档是完整的，从零开始照着做即可，不需要再去看其它文档。**

---

## 目录

1. [先搞清楚几个名词](#1-先搞清楚几个名词)
2. [原理一句话版](#2-原理一句话版)
3. [开始前的三项检查](#3-开始前的三项检查)
4. [准备 DLC 文件并检查是否解密](#4-准备-dlc-文件并检查是否解密)
5. [传到 Vita 方式一：USB 数据线（推荐新手）](#5-传到-vita-方式一usb-数据线推荐新手)
6. [传到 Vita 方式二：FTP 无线传输](#6-传到-vita-方式二ftp-无线传输)
7. [检查文件放对了没有](#7-检查文件放对了没有)
8. [启动游戏验证](#8-启动游戏验证)
9. [不想要了怎么回退](#9-不想要了怎么回退)
10. [想同时保留原区域游戏可用](#10-想同时保留原区域游戏可用)
11. [出问题了怎么排查](#11-出问题了怎么排查)
12. [进阶：原理与技术细节（可选读）](#12-进阶原理与技术细节可选读)

---

## 1. 先搞清楚几个名词

看不懂文档里的词？先对照这张表。

| 名词 | 解释 |
|---|---|
| **Vita / PSV** | PlayStation Vita 掌机 |
| **HENkaku / taiHEN** | Vita 的破解环境。装好破解后，才能加载插件 |
| **插件** | 破解系统开机时加载的小程序。配置文件在 `ur0:/tai/config.txt` |
| **rePatch reLoaded** | 一个**插件**（文件名 `repatch_ex.skprx`）。它的作用是让游戏从内存卡上的文件夹读文件，而不是只从原游戏包里读。**本教程能成立全靠它** |
| **ux0:** | Vita 内存卡（记忆棒）的根目录。`ux0:/reAddcont` 就是内存卡根目录下的 `reAddcont` 文件夹 |
| **ur0:** | Vita 内置存储，插件配置放在这里（`ur0:/tai/config.txt`） |
| **Title ID（标题 ID）** | 每个游戏唯一的编号。**日版 P5D = PCSG01030**；港版/亚洲版 = PCSH10109；美版 = PCSE01275 |
| **DLC** | 追加内容（追加服装、歌曲等） |
| **addcont** | Vita 官方对 DLC 的称呼 |
| **reAddcont** | rePatch 插件专用的 DLC 目录（不是官方目录），本教程就靠它 |
| **ADDCONTDLCD00009** | 某个 DLC 的文件夹。P5D 的 DLC 文件夹都是 `ADDCONT` + `DLCD编号` 这种格式 |
| **cpk** | 游戏/DLC 的数据包文件。`DLCD00009.cpk` 就是编号 9 的 DLC 数据包 |
| **解密 CPK / 明文 CPK** | 正常买的 DLC 是加密的；本教程要求用**已解密**的 DLC。文件开头是 `CPK `（英文 CPK + 一个空格）就是解密好的 |
| **VitaShell** | Vita 上最常用的文件管理器，可以开 USB 或 FTP 往 Vita 里传文件 |
| **FTP** | 电脑和 Vita 之间通过 Wi-Fi 传文件的方式，VitaShell 里可以开启 |
| **USB 模式** | 用数据线连电脑，电脑上会多一个盘符（例如 F 盘），里面就是 Vita 内存卡 |

---

## 2. 原理一句话版

> P5D 加载 DLC 时，是从固定路径 `addcont0:/ADDCONT<编号>/<编号>.cpk` 读的。
> rePatch 插件会把 `addcont0:` 重定向到内存卡上的 `ux0:/reAddcont/<当前游戏的 Title ID>/`。
> 所以只要把 **解密好的 DLC 文件夹** 按 `ux0:/reAddcont/PCSG01030/ADDCONT<编号>/<编号>.cpk`
> 放好，日版卡带就能读到。DLC 授权检查也被 rePatch 一并绕过（它只看文件夹在不在）。

三个核心要素：

1. 目录必须是 `ux0:/reAddcont/PCSG01030/`（PCSG01030 是日版卡带的 Title ID）
2. 里面的子文件夹必须保持 `ADDCONTDLCD00009` 这种名字（游戏代码写死的）
3. 每个 `DLCDxxxxx.cpk` 必须是**解密状态**（否则读不了）

---

## 3. 开始前的三项检查

### 3.1 机器必须是破解系统

打开 Vita 上的 **VitaShell**（文件管理器）。能正常打开就说明破解环境基本就绪。

### 3.2 必须装了 rePatch reLoaded 插件

在 VitaShell 里打开：

```
ur0:/tai/config.txt
```

找到 `*KERNEL` 这一段，里面应该有一行：

```
ur0:tai/repatch_ex.skprx
```

- **有这行** → 继续下一步
- **没有这行** → 需要先安装 rePatch reLoaded 插件：下载插件文件放到 `ur0:/tai/`，在 `config.txt` 的 `*KERNEL` 段加上 `ur0:tai/repatch_ex.skprx`，然后**重启机器**（改插件必须重启才生效）
- 注意：改完 config.txt 后**一定要重启机器**，否则插件不生效

### 3.3 游戏必须是日版卡带 PCSG01030

本教程针对日版卡带。如果你不确定，看卡带正面包装上的编号，或者游戏图标信息里的 Title ID。

> 港版（亚洲版 PCSH10109）游戏如果也装了 rePatch，同样可以用这套方法，
> 只需把 `PCSG01030` 换成港版的 Title ID（PCSH10109）。其它区域版本理论相同。

---

## 4. 准备 DLC 文件并检查是否解密

### 4.1 DLC 文件夹应该长什么样

在电脑上准备好**港版（亚洲版）**的 P5D DLC 文件夹，内容类似：

```
任意名字的母文件夹/
├── ADDCONTDLCD00009
│   ├── DLCD00009.cpk
│   └── sce_sys
│       ├── param.sfo
│       ├── keystone
│       └── clearsign
├── ADDCONTDLCD00010
│   ├── DLCD00010.cpk
│   └── sce_sys
...
```

P5D 全套 DLC 是 **59 个 `ADDCONTDLCDxxxxx` 文件夹，总大小约 2.4 GB**。

> 本教程的实测对象就是这一份港版 DLC（约 2.4 GB）。

### 4.2 检查是否解密（重要）

**没解密的 DLC 放进去不会显示。**

**方法一：用本仓库的检查工具**

电脑上需要 Python。命令行（Win+R 输入 `cmd` 回车）执行：

```
python tools/check_dlc.py "你的DLC文件夹路径"
```

每一项都输出 `OK`，最后显示「异常 0」→ 可以用。
出现 `ENCRYPTED(...)` → 这份 DLC 是加密的，不能用，需要先找解密版。

**方法二：手动看文件头**

用十六进制查看器打开任意一个 `DLCDxxxxx.cpk`，看最开头 4 个字节：

- `43 50 4B 20`（等于英文字符 `CPK `）→ 解密 OK
- 其它乱码 → 加密，不能用

---

## 5. 传到 Vita 方式一：USB 数据线（推荐新手）

### Vita 这边

1. 打开 VitaShell
2. 按 **Select** 键，选择 **USB 模式**（部分版本在菜单里选「Enable USB」）
3. 用数据线把 Vita 连到电脑

### 电脑这边

4. 「此电脑」里会多出一个盘符（例如 **F:**），这就是 Vita 的内存卡
5. 打开这个盘符，能看到 `app`、`data`、`tai` 等文件夹
6. 进入 `reAddcont` 文件夹
   - 如果没有 `reAddcont` → 自己在内存卡根目录新建一个，名字必须是 `reAddcont`
7. 进入 `reAddcont` 后，如果没有 `PCSG01030` → 新建一个文件夹，名字必须是 `PCSG01030`
8. 打开你电脑上准备好的 DLC 母文件夹，把里面 **59 个 `ADDCONT...` 文件夹**（注意：是这些子文件夹，不是母文件夹本身）复制到：

```
F:\reAddcont\PCSG01030\
```

复制完成后的正确结构：

```
F:\reAddcont\PCSG01030\ADDCONTDLCD00009\DLCD00009.cpk
F:\reAddcont\PCSG01030\ADDCONTDLCD00010\DLCD00010.cpk
...
```

> **最常见的错误**：把母文件夹整个复制过去，变成
> `F:\reAddcont\PCSG01030\XXX\ADDCONTDLCD00009\...`（多了一层）→ 游戏读不到。
> `ADDCONTDLCD00009` 必须**直接**位于 `PCSG01030` 下面。

9. 复制完约 2.4 GB，等进度条走完
10. 在电脑上「安全弹出」这个盘符（或按 Vita 提示断开）
11. 回到 VitaShell，退出 USB 模式

---

## 6. 传到 Vita 方式二：FTP 无线传输

### Vita 这边

1. 打开 VitaShell，选择 **FTP** 启动服务
2. 屏幕上会显示地址，例如 `192.168.1.100:1337`（记下来，每台机器可能不同）

### 电脑这边

3. 打开「此电脑 / 资源管理器」
4. 在地址栏输入（换成你 Vita 显示的地址）：

```
ftp://192.168.1.100:1337/
```

5. 回车后能看到 Vita 根目录（有 `ux0:`、`ur0:` 等）
6. 进入 `ux0:` → `reAddcont`
   - 没有 `reAddcont` → 新建
7. 在 `reAddcont` 里新建（或进入）`PCSG01030` 文件夹
8. 把电脑上 DLC 母文件夹里的 **59 个 `ADDCONT...` 文件夹**复制进去
9. 如果 `reAddcont` 里已经有原来区域的同名 DLC 文件夹（例如 `PCSH10109`），
   可以直接用 FTP 工具把它**重命名**为 `PCSG01030`，这样不用重新传 2.4 GB，瞬间完成

---

## 7. 检查文件放对了没有

在 Vita 上打开 VitaShell，进入：

```
ux0:/reAddcont/PCSG01030/
```

应该看到很多 `ADDCONTDLCDxxxxx` 文件夹（P5D 全套是 59 个）。
随便进一个，例如 `ADDCONTDLCD00009`，里面应该有：

```
DLCD00009.cpk
sce_sys/
```

对照检查：

- ✅ 层级正确 → 去下一步
- ❌ 多套了一层（`PCSG01030/PCSH10109/ADDCONT...`）→ 把里面的 `ADDCONT...` 文件夹移上来
- ❌ 放在了 `ux0:/addcont/`（少了 `re`）→ 移到 `ux0:/reAddcont/`
- ❌ 文件夹名不是 `PCSG01030` → 改成日版卡带的 Title ID

---

## 8. 启动游戏验证

1. 在 Vita 主界面，把 P5D **完全关闭**：
   按 **PS 键** → 选择**关闭应用程序**（不是只退回标题画面）
2. 重新启动游戏
3. 进入 DLC 相关菜单（游戏内商店 / 服装 / 曲目）
4. 看 DLC 内容是否出现

出现了 → **成功！**
没出现 → 看第 11 节排查。

---

## 9. 不想要了怎么回退

把 `ux0:/reAddcont/PCSG01030` 文件夹删掉，或者改回原来区域的名字即可。

- 不影响游戏本体
- 不影响存档
- 随时可以恢复原来的状态

---

## 10. 想同时保留原区域游戏可用

如果你既想让日版卡带用，也想让原来的港版游戏（或其它区域游戏）用，就放两份：

```
ux0:/reAddcont/PCSG01030/    <- 日版卡带用（复制一份）
ux0:/reAddcont/PCSH10109/    <- 原区域游戏用（原来的那份）
```

缺点：DLC 约 2.4 GB，双份会占双倍空间。

---

## 11. 出问题了怎么排查

按顺序检查，每一条都要在 Vita 上确认：

### ① 文件夹层级对不对？

正确：

```
ux0:/reAddcont/PCSG01030/ADDCONTDLCD00009/DLCD00009.cpk
```

错误示例：

```
ux0:/reAddcont/PCSG01030/PCSH10109/ADDCONTDLCD00009/...   ← 多套了一层
ux0:/reAddcont/PCSH10109/ADDCONTDLCD00009/...             ← 文件夹名不是日版 Title ID
ux0:/addcont/PCSG01030/...                                ← 放错目录（少了 re）
```

### ② DLC 是不是加密的？

用第 4.2 节的方法检查：文件头必须是 `CPK `。
出现 `ENCRYPTED(...)` 的都不能用，需要解密版。

### ③ 游戏有没有完全重启？

按 PS 键 → 关闭应用程序 → 重新打开。
只退回标题画面不算重启，插件和 DLC 列表都不会重新加载。

### ④ 插件装没装、机器重启过没有？

VitaShell 打开 `ur0:/tai/config.txt`，`*KERNEL` 段里要有 `repatch_ex.skprx`。
每次修改这个文件后，**必须重启机器**才生效。

### ⑤ 系统版本

rePatch reLoaded 官方说明支持 3.60–3.68 及部分更高版本。
系统太旧/太新要确认插件有对应版本。

### ⑥ 部分 DLC 有、部分没有？

不同区域的 DLC 编号可能不完全对应（比如日版第 30 号 DLC 和港版第 30 号内容可能不同）。
这是编号差异，不是操作错误。可以对照每个文件夹里 `sce_sys/param.sfo` 的 `TITLE` 字段，
把内容放到游戏期望的编号文件夹里。

### ⑦ 游戏卡死/闪退？

先删除 `ux0:/reAddcont/PCSG01030` 恢复原状，确认游戏能正常启动。
如果确认是某个 DLC 引起的，只删掉对应编号的文件夹再试。

---

## 12. 进阶：原理与技术细节（可选读）

> 只想成功玩到 DLC 的话，上面已经够了，这部分可以不看。

### 12.1 rePatch 的 DLC 重定向

rePatch reLoaded 通过 hook `SceFios2Kernel` 的 overlay 接口实现重定向：

- `app0:`（游戏本体）→ `ux0:/rePatch/<运行中游戏的 Title ID>/`
- `addcont0:`（DLC）→ `ux0:/reAddcont/<运行中游戏的 Title ID>/`

关键：`<Title ID>` 来自**当前运行的游戏进程**，不是 DLC 文件自身的 Title ID。
所以日版卡带运行时只会去读 `ux0:/reAddcont/PCSG01030/`。

### 12.2 游戏读取 DLC 的固定路径

P5D 日版 eboot 里可以直接找到这些字符串：

```
ADDCONT%s
addcont0:/ADDCONT%s/%s.cpk
JP0005-PCSG01030_00
```

即游戏访问 DLC 的路径被写死为：

```
addcont0:/ADDCONT<DLCD编号>/<DLCD编号>.cpk
```

经过 rePatch 重定向后，实际读取的是：

```
ux0:/reAddcont/PCSG01030/ADDCONT<DLCD编号>/<DLCD编号>.cpk
```

这就是为什么 DLC 文件夹名必须保持 `ADDCONTDLCDxxxxx`，不能随便改。

### 12.3 为什么不需要授权文件（.rif）

rePatch 还 hook 了 `SceAppMgrDrmOpen` / `SceAppMgrDrmClose`，核心逻辑（伪代码）：

```c
static int confirmDlc(char *filepath, const char *adcont_id) {
    snprintf(filepath, PATH_MAX, "%s/%s", addcont_overlay.src, adcont_id);
    return checkFile(filepath);   // 只检查路径是否存在
}

static int sceAppMgrDrmOpenForDriver_patched(drm_opts *drmOpt, int r2) {
    int ret = TAI_CONTINUE(...);
    if (ret < 0 && !sceSblACMgrIsSceShell(0))
        ret = confirmDlc(dlc_path, drmOpt->adcont_id) ? 0 : ret;
    return ret;
}
```

- `adcont_id` 是 20 字节的短 ID（如 `ADDCONTDLCD00009`），不是完整 content id
- 只要 `ux0:/reAddcont/PCSG01030/<adcont_id>` 文件夹存在，DRM 校验就会返回成功
- 所以不需要为其它区域 DLC 准备任何授权文件

### 12.4 DLC 的 param.sfo 实测量

样例（`ADDCONTDLCD00009/sce_sys/param.sfo`）：

```
ATTRIBUTE   = 0
CATEGORY    = ac
CONTENT_ID  = UP2611-PCSE01275_00-ADDCONTDLCD00009
PUBTOOLINFO = c_date=20180904
TITLE       = P5D: Atlus Selection Set
TITLE_ID    = PCSE01275
VERSION     = 01.00
```

**补充说明：** 有些流传的「港版/亚洲版 DLC」包，param.sfo 里显示的却是**美版** content id
（`UP2611-PCSE01275_00-...`）。这说明来源标签不一定准确，要以 param.sfo 为准。
但这不影响加载——rePatch 不校验 DLC 的 content id，只按运行游戏的 Title ID 找文件夹。
（本教程实测的是港版 DLC；其它区域版本未实测，理论上同样适用。）

---

## 环境与免责声明

**实测组合：**

- PS Vita（HENkaku / taiHEN 破解）
- rePatch reLoaded 插件（`repatch_ex.skprx`）
- 日版卡带 PCSG01030 + 官方更新 1.03
- 港版（亚洲版 PCSH10109）P5D DLC 解密包，59 个包，约 2.4 GB
  （其它区域版本尚未实测，理论可用）

**免责声明：**

本仓库仅为兼容性研究记录，不包含任何游戏本体或 DLC 数据，不鼓励盗版。
请使用自己合法拥有的游戏与 DLC 数据。
