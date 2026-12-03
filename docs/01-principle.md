# 原理解析：rePatch 如何让游戏读取 reAddcont 里的 DLC

## 1. rePatch 的 overlay 机制

rePatch reLoaded 通过 hook `SceFios2Kernel` 的 overlay 接口，把游戏的某些虚拟挂载点
重定向到存储卡上的目录：

- `app0:`  游戏本体 → `ux0:/rePatch/<运行中游戏的 Title ID>/`
- `addcont0:`  DLC → `ux0:/reAddcont/<运行中游戏的 Title ID>/`
- `patch:` 更新数据 → `ux0:/rePatch/<Title ID>/`（本仓库不涉及）

关键点：`<Title ID>` 来自**当前运行的游戏进程**，不是 DLC 文件自身的 Title ID。
所以日版卡带（PCSG01030）运行时，rePatch 只会去看 `ux0:/reAddcont/PCSG01030/`。

（源码：rePatch reLoaded 的 `overlayHandler()`，其中 `addcontFolder"/%s"` 的 `%s`
为 `sceKernelGetProcessTitleId()` 的结果。）

## 2. P5D 打开 DLC 的路径

P5D 日版 eboot 中可以直接找到这些字符串：

```
ADDCONT%s
addcont0:/ADDCONT%s/%s.cpk
JP0005-PCSG01030_00
```

即游戏访问 DLC 的路径固定为：

```
addcont0:/ADDCONT<DLC编号>/<DLC编号>.cpk
```

rePatch 的 overlay 会把它重定向到：

```
ux0:/reAddcont/PCSG01030/ADDCONT<DLC编号>/<DLC编号>.cpk
```

这就是为什么 DLC 文件夹必须保持 `ADDCONTDLCDxxxxx` 命名——这是游戏代码里写死的路径。

## 3. DLC 授权（DRM）校验如何被绕过

rePatch 还 hook 了 `SceAppMgrDrmOpen` / `SceAppMgrDrmClose`。伪代码：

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

- `adcont_id` 是 20 字节的短 ID（如 `ADDCONTDLCD00009`），不是完整 content id。
- 只要 `ux0:/reAddcont/PCSG01030/<adcont_id>` 这个文件夹存在，DRM 校验就被视为通过。
- 因此**不需要**为该区域 DLC 准备任何授权文件（.rif）。

## 4. 为什么 DLC 的 cpk 必须是解密的

正常授权模式下，DLC 内容由系统按 license 解密后再交给游戏；
而这里游戏直接通过 FIOS 打开 `addcont0:/...cpk` 文件，rePatch 只是把路径映射到存储卡，
**没有解密层**。所以磁盘上的 cpk 必须是解密后的明文 CPK（文件头 `43 50 4B 20` = `CPK `）。

如果用的是未解密的 DLC（例如直接购买安装的加密内容），
需要先用对应工具离线解密（本仓库不提供解密工具与密钥）。
