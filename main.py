#!/usr/bin/env python3
"""make.fun 悬赏参赛程序：Sum up 6 December's world news in one image.

功能：把与本程序同目录的 entry.png 原样复制到输出目录。
只用 Python 3.13 标准库，不联网、不生成随机内容，
两次运行输出的字节完全相同（纯文件复制）。

输出位置：
  1. /output/entry.png（make.fun 沙箱的约定输出目录，不存在则创建）
  2. ./output/entry.png（脚本所在目录下的 output/，便于本地测试）
"""

import hashlib
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def copy_to(src: Path, dest_dir: Path) -> Path:
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / SOURCE_NAME
    shutil.copyfile(src, dest)  # 纯字节复制，不改写任何内容
    return dest


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    src = script_dir / SOURCE_NAME
    if not src.is_file():
        print(f"error: {src} not found", file=sys.stderr)
        return 1

    src_hash = sha256_of(src)
    src_size = src.stat().st_size
    print(f"source: {src} ({src_size} bytes, sha256 {src_hash})")

    destinations = [
        Path("/output"),            # make.fun 沙箱输出目录
        script_dir / "output",      # 本地测试输出目录
    ]

    written = []
    for dest_dir in destinations:
        try:
            dest = copy_to(src, dest_dir)
        except OSError as exc:
            print(f"warning: cannot write to {dest_dir}: {exc}", file=sys.stderr)
            continue
        dest_hash = sha256_of(dest)
        if dest_hash != src_hash:
            print(f"error: hash mismatch for {dest}", file=sys.stderr)
            return 1
        print(f"wrote: {dest} ({dest.stat().st_size} bytes, sha256 {dest_hash})")
        written.append(dest)

    if not written:
        print("error: no output written", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
