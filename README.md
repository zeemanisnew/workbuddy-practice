# workbuddy-practice

用 WorkBuddy 处理日常任务的实践记录：文章 + 可运行示例。

重点不是"介绍功能"，而是把每个流程真正跑通、把边界和坑写清楚。

---

## 内容索引

### 文章

| 日期 | 标题 | 标签 |
| --- | --- | --- |
| 2026-12-01 | [用 WorkBuddy 提取 B 站视频字幕，并自动生成摘要](articles/2026-12-01-bilibili-subtitle-to-summary.md) | 字幕 / 摘要 / B站 |

### Demo

| 编号 | 名称 | 说明 |
| --- | --- | --- |
| 001 | [B 站字幕导出](demos/001-bilibili-subtitle/) | 按 BV 号导出 txt / srt 字幕，纯标准库 |

---

## 目录结构

```
workbuddy-practice/
├── README.md          # 本文件：索引
├── STRUCTURE.md       # 目录约定（新增内容前先读）
├── articles/          # 文章
├── demos/             # 可运行示例
├── assets/            # 图片、截图
├── templates/         # 新建内容的模板
└── scripts/           # 仓库级工具（结构检查）
```

完整规则见 [STRUCTURE.md](STRUCTURE.md)。三条最关键的：

1. 文章命名 `YYYY-MM-DD-kebab-slug.md`，demo 命名 `NNN-kebab-slug/`
2. 文件名只用小写字母、数字、连字符，中文标题写在 frontmatter 里
3. 新增内容后同步更新本文件的索引表

---

## 快速开始

```bash
git clone git@github.com:zeemanisnew/workbuddy-practice.git
cd workbuddy-practice
```

跑一个 demo：

```bash
cd demos/001-bilibili-subtitle
python src/fetch_bilibili_subtitle.py BV1xx411c7mD --cookie "你的SESSDATA"
```

只依赖 Python 标准库，不需要 `pip install`。

---

## 已知限制

- B 站字幕接口只对已登录用户开放，未登录返回空列表
- 视频本身没有字幕轨时无法导出（脚本不做语音转写）
- `SESSDATA` 等同于账号登录凭证，不要提交到仓库或分享给他人

---

## 关于内容真实性

本仓库每篇文章动笔前都会先验证结论，拿不到的数据不会编造。文章里的示例如果是为了说明效果而编写的，会明确标注"演示示例"。

---

## 免责说明

示例中涉及的第三方平台内容，版权归原作者所有。本项目仅用于个人学习与笔记整理。
