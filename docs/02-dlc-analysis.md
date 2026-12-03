# DLC 包结构分析

## 目录结构

实测的 P5D DLC 解包（59 个包）结构：

```
<DLC区域目录>/
├── ADDCONTDLCD00009/
│   ├── DLCD00009.cpk        (~50 MB，解密 CPK)
│   └── sce_sys/
│       ├── param.sfo
│       ├── keystone
│       └── clearsign
├── ADDCONTDLCD00010/
...
```

- 文件夹名 = `ADDCONT` + `DLC编号`，与游戏代码里的路径格式一致。
- `sce_sys/` 里的内容不是游戏读取 DLC 所必需（rePatch 只做路径映射），
  但保留完整结构更接近原始安装形态。

## param.sfo 分析

用 `tools/check_dlc.py` 解析出的样例（ADDCONTDLCD00009）：

```
ATTRIBUTE   = 0
CATEGORY    = ac
CONTENT_ID  = UP2611-PCSE01275_00-ADDCONTDLCD00009
PUBTOOLINFO = c_date=20180904
TITLE       = P5D: Atlus Selection Set
TITLE_ID    = PCSE01275
VERSION     = 01.00
```

**重要发现：**

1. 很多流传的「亚洲版/港版 DLC」包，`param.sfo` 里实际是**美版** content id
   （`UP2611-PCSE01275_00-...`）。这说明文件名/来源标签不可靠，要以 param.sfo 为准。
2. 但**这不影响加载**：rePatch 不校验 DLC 的 content id，只按游戏运行时 Title ID 找文件夹。
   所以美版 DLC 也能被日版卡带读取（只要 cpk 已解密）。
3. 日版游戏 eboot 内的 content id 前缀是 `JP0005-PCSG01030_00`，
   这只用于游戏自身的逻辑判断，不影响 rePatch 的路径映射。

## 解密状态判断

用十六进制查看任意 `DLCDxxxxx.cpk` 开头：

| 开头字节 | 含义 |
|---|---|
| `43 50 4B 20`（`CPK `） | 解密 CPK，可直接使用 |
| 其它随机字节 | 未解密/加密，需要先解密 |

批量检查请用 `tools/check_dlc.py`。
