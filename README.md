# workbuddy-practice

用 WorkBuddy 处理日常任务的实践项目集合。

## 目录

```
workbuddy-practice/
├── docs/
│   └── WorkBuddy提取B站字幕并生成摘要-使用教程.md    ← 主文章
├── scripts/
│   └── fetch_bilibili_subtitle.py                     ← 字幕导出脚本
└── README.md
```

## 这个项目讲什么

一篇面向普通用户的操作教程：怎么把 B 站视频的字幕取出来，再交给 WorkBuddy 生成结构化摘要。

核心观点：**WorkBuddy 负责"读懂"文字，不负责"听见"声音。** 字幕获取需要额外一步，摘要生成才是它的主场。

阅读：[docs/WorkBuddy提取B站字幕并生成摘要-使用教程.md](docs/WorkBuddy提取B站字幕并生成摘要-使用教程.md)

## 快速开始（脚本）

```bash
# 1. 从浏览器拿 SESSDATA：F12 -> Application -> Cookies -> bilibili.com
# 2. 导出字幕
python scripts/fetch_bilibili_subtitle.py BV1xx411c7mD --cookie "你的SESSDATA"

# 需要 SRT 格式（带时间轴，可导入剪辑软件）
python scripts/fetch_bilibili_subtitle.py BV1xx411c7mD --cookie "xxx" --format srt -o out.srt
```

只依赖 Python 标准库，无需安装第三方包。

## 已知限制

- B 站字幕接口只对已登录用户开放，未登录返回空列表
- 视频本身没有字幕轨时无法导出（脚本不做语音转写）
- `SESSDATA` 等同于账号登录凭证，不要提交到仓库或分享给他人

## 免责说明

字幕内容版权归原视频作者所有，本项目仅用于个人学习与笔记整理。
