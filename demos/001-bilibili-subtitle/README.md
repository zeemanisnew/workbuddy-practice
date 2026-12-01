# 001 · B 站字幕导出

按 BV 号把 B 站视频的字幕导出成纯文本或 SRT 字幕文件，方便交给 AI 做摘要。

配套文章：[用 WorkBuddy 提取 B 站视频字幕，并自动生成摘要](../../articles/2026-12-01-bilibili-subtitle-to-summary.md)

## 它解决什么问题

B 站的字幕在网页上只能看、不能导出。想用 AI 总结一个视频，得先把字幕变成一份文本文件——这个脚本就干这一件事。

## 运行

```bash
python src/fetch_bilibili_subtitle.py BV1xx411c7mD --cookie "你的SESSDATA"
```

输出 `BV1xx411c7mD.txt`，格式如下：

```
[00:12] 那我们接下来说缓存
[00:18] 缓存这个东西呢，很多人第一反应就是加个 Redis
```

常用参数：

| 参数 | 说明 |
| --- | --- |
| `--cookie` | SESSDATA 值，也可用环境变量 `BILI_SESSDATA` |
| `--format` | `txt`（默认，适合喂给 AI）或 `srt`（带时间轴，可导入剪辑软件） |
| `-o` | 指定输出路径 |

导出 SRT：

```bash
python src/fetch_bilibili_subtitle.py BV1xx411c7mD --cookie "xxx" --format srt -o out.srt
```

## 怎么拿 SESSDATA

1. 浏览器登录 B 站
2. `F12` → **Application**（应用）→ **Cookies** → `https://www.bilibili.com`
3. 找到 `SESSDATA`，复制 Value

> `SESSDATA` 等同于账号登录凭证。用完可在 B 站退出登录使其失效，不要提交到仓库或分享给他人。

## 依赖

Python 3.8+，**只用标准库**，不需要 `pip install`。

## 已知限制

- **必须登录**。B 站字幕接口对未登录请求返回空列表，不带 `--cookie` 一定失败
- **视频本身得有字幕轨**。脚本不做语音转写，没字幕的视频导不出来
- 优先取中文字幕，没有中文时取第一个可用字幕轨
- 只处理单 P 视频，多 P 视频默认取第一 P
- B 站接口可能变更，失效时需自行调整 `api.bilibili.com/x/player/v2` 的调用

## 实测行为

```
$ python src/fetch_bilibili_subtitle.py BV1oa1SzYESK
[提示] 未提供 SESSDATA，B 站通常会对未登录请求返回空字幕列表

视频: 《绝区零》知更鸟角色展示 | 幕间飞行
时长: 10 分 55 秒
[错误] 该视频没有可用字幕，或当前未登录。
       请确认：1) 视频本身有字幕轨  2) --cookie 传入的是有效的 SESSDATA
```

拿不到数据时明确报错，不会输出空文件或编造内容。
