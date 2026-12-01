#!/usr/bin/env python3
"""从 B 站视频导出字幕文本。

用法:
    python fetch_bilibili_subtitle.py BV1xx411c7mD --cookie "你的SESSDATA"
    python fetch_bilibili_subtitle.py BV1xx411c7mD --cookie "xxx" --format srt -o out.srt

说明:
    B 站的字幕数据只对已登录用户开放，未登录调用接口会返回空列表。
    因此必须提供 SESSDATA（浏览器 F12 -> Application -> Cookies -> bilibili.com）。
"""

import argparse
import json
import os
import re
import sys
import urllib.request

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def _get(url, cookie=""):
    req = urllib.request.Request(url)
    req.add_header("User-Agent", UA)
    req.add_header("Referer", "https://www.bilibili.com")
    if cookie:
        req.add_header("Cookie", cookie)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_video_info(bvid):
    data = _get(f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}")
    if data.get("code") != 0:
        sys.exit(f"[错误] 获取视频信息失败: {data.get('message')}")
    d = data["data"]
    return {"aid": d["aid"], "cid": d["cid"], "title": d["title"], "duration": d["duration"]}


def get_subtitle_url(aid, cid, cookie):
    data = _get(f"https://api.bilibili.com/x/player/v2?aid={aid}&cid={cid}", cookie)
    if data.get("code") != 0:
        sys.exit(f"[错误] 获取字幕列表失败: {data.get('message')}")

    subs = ((data.get("data") or {}).get("subtitle") or {}).get("subtitles") or []
    if not subs:
        sys.exit(
            "[错误] 该视频没有可用字幕，或当前未登录。\n"
            "       请确认：1) 视频本身有字幕轨  2) --cookie 传入的是有效的 SESSDATA"
        )

    # 优先中文
    for s in subs:
        if s.get("lan", "").startswith("zh"):
            return s["subtitle_url"], s.get("lan_doc", "中文")
    return subs[0]["subtitle_url"], subs[0].get("lan_doc", "")


def fetch_body(subtitle_url):
    if subtitle_url.startswith("//"):
        subtitle_url = "https:" + subtitle_url
    with urllib.request.urlopen(
        urllib.request.Request(subtitle_url, headers={"User-Agent": UA}), timeout=30
    ) as resp:
        return json.loads(resp.read().decode("utf-8")).get("body", [])


def ts(sec, sep=","):
    h, rem = divmod(float(sec), 3600)
    m, s = divmod(rem, 60)
    ms = int(round((s - int(s)) * 1000))
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{ms:03d}"


def to_txt(body):
    lines = []
    for item in body:
        mm, ss = divmod(int(item["from"]), 60)
        lines.append(f"[{mm:02d}:{ss:02d}] {item['content'].strip()}")
    return "\n".join(lines)


def to_srt(body):
    out = []
    for i, item in enumerate(body, 1):
        out.append(
            f"{i}\n{ts(item['from'])} --> {ts(item['to'])}\n{item['content'].strip()}\n"
        )
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="导出 B 站视频字幕")
    ap.add_argument("bvid", help="视频 BV 号，如 BV1xx411c7mD")
    ap.add_argument("--cookie", default=os.environ.get("BILI_SESSDATA", ""),
                    help="SESSDATA 值，也可用环境变量 BILI_SESSDATA")
    ap.add_argument("--format", choices=["txt", "srt"], default="txt")
    ap.add_argument("-o", "--output", help="输出文件路径")
    args = ap.parse_args()

    if not re.match(r"^BV[0-9A-Za-z]{10}$", args.bvid):
        sys.exit("[错误] BV 号格式不对，应为 BV + 10 位字符")

    if not args.cookie:
        print("[提示] 未提供 SESSDATA，B 站通常会对未登录请求返回空字幕列表\n")

    info = get_video_info(args.bvid)
    print(f"视频: {info['title']}")
    print(f"时长: {info['duration'] // 60} 分 {info['duration'] % 60} 秒")

    url, lang = get_subtitle_url(info["aid"], info["cid"], args.cookie)
    print(f"字幕: {lang}")

    body = fetch_body(url)
    print(f"条数: {len(body)}")

    content = to_txt(body) if args.format == "txt" else to_srt(body)
    out = args.output or f"{args.bvid}.{args.format}"
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"已保存: {os.path.abspath(out)}")


if __name__ == "__main__":
    main()
