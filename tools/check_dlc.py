#!/usr/bin/env python3
"""check_dlc.py — P5D DLC 解包检查工具

用法:
    python check_dlc.py <DLC目录> [--tsv out.tsv]

检查内容:
  1. 每个 ADDCONTDLCDxxxxx 目录是否存在对应的 DLCDxxxxx.cpk
  2. cpk 是否为解密状态（文件头应为 b"CPK "）
  3. 解析 sce_sys/param.sfo，输出 CONTENT_ID / TITLE_ID / TITLE

只读取本地目录，不上传、不修改任何文件。
"""
import argparse
import io
import os
import struct
import sys


def parse_sfo(path):
    d = open(path, "rb").read()
    if d[:4] != b"\x00PSF":
        return {}
    key_table, data_table = struct.unpack_from("<II", d, 0x08)
    count = struct.unpack_from("<I", d, 0x10)[0]
    out = {}
    for i in range(count):
        off = 0x14 + i * 16
        key_off, fmt, dlen, dmax = struct.unpack_from("<HHII", d, off)
        doff = struct.unpack_from("<I", d, off + 12)[0]
        key = d[key_table + key_off: d.index(b"\x00", key_table + key_off)].decode("utf-8", "replace")
        raw = d[data_table + doff: data_table + doff + dlen]
        out[key] = raw.rstrip(b"\x00").decode("utf-8", "replace")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dlc_dir")
    ap.add_argument("--tsv", default=None)
    args = ap.parse_args()

    root = args.dlc_dir
    if not os.path.isdir(root):
        sys.exit("目录不存在: " + root)

    rows = []
    ok = bad = 0
    for name in sorted(os.listdir(root)):
        p = os.path.join(root, name)
        if not (os.path.isdir(p) and name.startswith("ADDCONT")):
            continue
        dlc_id = name[len("ADDCONT"):]          # 例如 DLCD00009
        cpk = os.path.join(p, dlc_id + ".cpk")
        state = "OK"
        if not os.path.isfile(cpk):
            state = "MISSING_CPK"
            bad += 1
        else:
            with open(cpk, "rb") as f:
                head = f.read(4)
            if head != b"CPK ":
                state = "ENCRYPTED(%s)" % head.hex()
                bad += 1
            else:
                ok += 1
        sfo = os.path.join(p, "sce_sys", "param.sfo")
        meta = {}
        if os.path.isfile(sfo):
            try:
                meta = parse_sfo(sfo)
            except Exception:
                pass
        rows.append((name, state, meta.get("CONTENT_ID", ""), meta.get("TITLE_ID", ""), meta.get("TITLE", "")))
        print("%-18s %-14s %-38s %s" % (name, state, meta.get("CONTENT_ID", ""), meta.get("TITLE", "")))

    print("\n共 %d 个 DLC：解密可用 %d，异常 %d" % (len(rows), ok, bad))

    if args.tsv:
        with io.open(args.tsv, "w", encoding="utf-8", newline="\n") as f:
            f.write("folder\tstate\tcontent_id\ttitle_id\ttitle\n")
            for r in rows:
                f.write("\t".join(r) + "\n")
        print("已写出:", args.tsv)

    sys.exit(0 if bad == 0 else 1)


if __name__ == "__main__":
    main()
