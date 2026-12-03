# 常见问题

## Q1：DLC 文件夹必须叫 ADDCONTDLCD00009 吗？能改吗？

不能改。P5D 的 eboot 里写死了 `addcont0:/ADDCONT%s/%s.cpk`，
rePatch 只负责把这个虚拟路径映射到 `ux0:/reAddcont/<Title ID>/`，
所以文件夹名和 cpk 文件名必须与游戏请求的完全一致。

## Q2：需要装 NoNpDrm 或伪造授权吗？

不需要。rePatch 的 DRM hook 只检查 `ux0:/reAddcont/<Title ID>/<adcont_id>`
目录是否存在，存在即视为已授权。前提是 DLC 的 cpk 已经解密。

## Q3：为什么我的 DLC 放进去了但游戏里不显示？

按顺序排查：

1. 目录是不是放错层了：必须是 `ux0:/reAddcont/PCSG01030/ADDCONTDLCD00009/`，
   不能是 `ux0:/reAddcont/PCSG01030/PCSH10109/ADDCONT...` 这种多套一层。
2. cpk 是否解密（文件头 `CPK `）。
3. 是否完全重启了游戏。
4. `repatch_ex.skprx` 是否在 `ur0:/tai/config.txt` 的 `*KERNEL` 段加载，
   并确认重启过机器。
5. 其它区域 DLC 编号与日版不一致时，个别内容可能缺失或错位——
   这是编号差异问题，不是解密问题。

## Q4：装了 NoNpDrm 会不会冲突？

不会。本方法走 reAddcont 路径；NoNpDrm 只影响授权/解密流程，
两者可以共存。

## Q5：DLC 数据放内存卡还是卡带？

此方法是纯文件放到 `ux0:/reAddcont/`，与卡带无关，也不修改卡带。

## Q6：会修改存档或游戏本体吗？

不会。删除 `ux0:/reAddcont/PCSG01030` 即完全恢复。
