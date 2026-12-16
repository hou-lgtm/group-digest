#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把导出的 jsonl 转成 digest 文本（时间 + 发言人 + 完整正文），供撰写日报通读。"""
import argparse
import json
import os


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jsonl", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    lines = []
    with open(a.jsonl, encoding="utf-8") as f:
        for raw in f:
            r = json.loads(raw)
            t = (r.get("text") or "").replace("\n", " ")
            lines.append(f"{r['time_str'][11:16]} [{r.get('kind')}] {r.get('sender')}: {t}")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "x", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"digest {len(lines)} 行 -> {a.out}")


if __name__ == "__main__":
    main()

