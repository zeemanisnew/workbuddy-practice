# 目录约定

这份文档定义了本仓库的结构规则。新增内容时按这里说的做，结构就不会随着内容增长而崩坏。

---

## 一、设计原则

**按"内容形态"分层，不按"主题"分层。**

新手最容易犯的错是按主题建目录，比如 `ai/`、`爬虫/`、`效率工具/`。问题是主题会无限增长，而且一篇讲"用 AI 爬 B 站"的文章同时属于两个主题，放哪都不对。半年后你会得到二十个各装两三篇文章的文件夹。

本仓库只用四种形态：**文章、代码、资源、模板**。这四类永远不会有第五种，所以结构天然稳定。主题信息不放在目录里，放在文章的 `tags` 字段和 demo 的 README 里，用搜索代替归类。

**其他三条原则：**

- **每个 demo 自包含**——自己的代码、数据、输出都在自己目录里，删掉任何一个 demo 不影响其他 demo
- **文件名只用 ASCII**——中文标题写在文件内容里，文件名用英文短横线连接，避免跨平台编码问题
- **约定要能被机器检查**——规则写得越模糊，半年后越容易被违反

---

## 二、顶层结构

```
workbuddy-practice/
├── README.md          # 仓库首页：这是什么、怎么用、内容索引
├── STRUCTURE.md       # 本文件：目录约定
├── .gitignore
│
├── articles/          # 文章（纯文字产出）
├── demos/             # 可运行的示例代码
├── assets/            # 图片、截图、附件
├── templates/         # 新建内容的模板
└── scripts/           # 仓库级工具脚本（如结构检查）
```

| 目录 | 放什么 | 不放什么 |
| --- | --- | --- |
| `articles/` | 教程、笔记、复盘，Markdown 文件 | 代码、图片 |
| `demos/` | 能独立跑起来的示例，每个一个子目录 | 纯文档（除非是该 demo 的说明） |
| `assets/` | 文章配图、截图、gif | 代码依赖、数据集 |
| `templates/` | 新建文章/demo 时复制的样板 | 真实内容 |
| `scripts/` | 被多个 demo 共用的工具脚本 | 只服务单个 demo 的代码（放那个 demo 里） |

**判断归属的口诀**：能被 `python xxx.py` 跑起来的东西进 `demos/`，只能读的东西进 `articles/`，被引用的图片进 `assets/`。

---

## 三、命名规范

### 文章

```
articles/YYYY-MM-DD-kebab-slug.md
```

- `YYYY-MM-DD` 是**创建日期**，不是修改日期。它决定了默认排序（新文章排在后面，符合时间线直觉）
- `kebab-slug` 用英文小写 + 连字符，概括主题，3-5 个词
- 中文标题写在文件内的 YAML frontmatter 里

示例：`articles/2026-12-01-bilibili-subtitle-to-summary.md`

### Demo

```
demos/NNN-kebab-slug/
```

- `NNN` 是三位序号，从 `001` 开始，**只增不改**。删掉某个 demo 后，它的序号不回收、不复用
- 序号的作用是给 demo 一个稳定的短标识，方便口头指代（"03 号那个"）

示例：`demos/001-bilibili-subtitle/`

### Demo 内部

```
demos/NNN-kebab-slug/
├── README.md      # 必填：这个 demo 干什么、怎么跑、依赖什么
├── src/           # 源码
├── data/          # 输入数据、样本（小文件入库，大文件写进 .gitignore）
└── output/        # 运行产物（不入库）
```

### 资源

```
assets/<article-slug>/NN-描述.ext
```

按所属文章分目录，文件名带序号保证顺序，描述用英文或拼音。

示例：`assets/2026-12-01-bilibili-subtitle-to-summary/01-subtitle-panel.png`

### 通用规则

| 允许 | 禁止 |
| --- | --- |
| 小写字母 `a-z` | 大写字母（大小写不敏感的文件系统会撞名） |
| 数字 `0-9` | 中文（编码、URL、命令行都可能出问题） |
| 连字符 `-`（文件名） | 空格（命令行要转义，链接要编码） |
| 下划线 `_`（仅 Python 脚本内部） | 特殊符号 `# ? & %` |

---

## 四、新增一篇文章

1. 复制模板：

   ```bash
   cp templates/article.md articles/2026-12-15-my-new-post.md
   ```

2. 改文件名里的日期和 slug，改 frontmatter 里的 `title`、`tags`、`summary`
3. 如果配了图，图放 `assets/2026-12-15-my-new-post/`，正文用相对路径引用：

   ```markdown
   ![字幕面板](assets/2026-12-15-my-new-post/01-subtitle-panel.png)
   ```

4. 如果这篇文章有配套代码，在 frontmatter 里填 `demo: demos/002-xxx`
5. 在 `README.md` 的文章索引表里加一行
6. 提交

**frontmatter 字段说明：**

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `title` | 是 | 中文标题，可以和文件名完全不同 |
| `date` | 是 | 创建日期，与文件名前缀一致 |
| `tags` | 是 | 3-6 个标签，用方括号数组，这是主要的检索手段 |
| `summary` | 是 | 一两句话，会显示在 README 索引里 |
| `demo` | 否 | 配套 demo 的相对路径 |
| `status` | 否 | `draft` / `published`，草稿不会进 README 索引 |

---

## 五、新增一个 demo

1. 建目录（序号取当前最大号 +1）：

   ```bash
   mkdir -p demos/002-my-new-demo/{src,data}
   cp templates/demo/README.md demos/002-my-new-demo/README.md
   ```

2. 写代码放 `src/`，样本数据放 `data/`，运行产物写进 `output/`（已在 `.gitignore` 里排除）
3. 填 `demos/002-my-new-demo/README.md`：用途、运行命令、依赖、已知限制
4. 在 `demos/README.md` 的索引表里加一行
5. 如果有对应文章，在 demo README 里链回去
6. 提交

**demo README 必须回答三个问题：**

- 这个 demo 解决什么问题？
- 怎么跑起来？（完整命令，包括依赖安装）
- 有什么已知限制或坑？

---

## 六、怎么保证结构不被破坏

### 硬约定（不允许破例）

1. 顶层只允许出现上面列出的五个目录 + 两个根文件。想加新顶层目录，先改这份文档并说明理由
2. 文章文件名必须是 `YYYY-MM-DD-` 开头
3. demo 目录名必须是 `NNN-` 开头
4. 任何 demo 的代码只能在自己的目录内读写文件，不能跨 demo 引用

### 内容增长的应对预案

结构会不会崩，取决于你有没有提前想好"量大了怎么办"。以下是预设的升级路径：

| 触发条件 | 做法 |
| --- | --- |
| 文章超过 100 篇 | `articles/` 下按年份分：`articles/2026/`、`articles/2027/`。**只在新年时切分，不回溯整理**，避免大规模改路径导致外链失效 |
| demo 超过 50 个 | `demos/` 下按领域分：`demos/bilibili/001-xxx/`。序号改为在各领域内独立递增 |
| 多个 demo 用到同一段代码 | 提到 `scripts/` 或 `lib/`，并在 STRUCTURE.md 记录它的用途 |
| 图片超过 200 张 | `assets/` 按文章分目录已经天然分散，不需要额外处理；如果单篇超过 20 张，考虑改用图床 |

**关键原则：升级时只加一层，不重组已有内容。** 加一层目录不会让任何旧链接失效（只要在 README 里维护索引），重组会让所有引用断掉。

### 每次提交前的自查

约定如果只能靠自觉，迟早会被违反。仓库里带了一个检查脚本：

```bash
bash scripts/check_structure.sh
```

它会检查五件事：顶层目录是否干净、文章命名是否合规、demo 命名是否合规且带 README、文件名是否含非 ASCII 字符、有没有凭证文件被误提交。全部通过时退出码为 0，可以直接串进 pre-commit 钩子。

想让它每次 commit 自动跑：

```bash
cat > .git/hooks/pre-commit <<'EOF'
#!/usr/bin/env bash
bash scripts/check_structure.sh || exit 1
EOF
chmod +x .git/hooks/pre-commit
```

---

## 七、README 索引的维护

`README.md` 里的文章索引表和 demo 索引表是**唯一的人工维护成本**。新增内容时忘了更新索引，等于内容不存在。

索引表格式：

```markdown
| 日期 | 标题 | 标签 |
| --- | --- | --- |
| 2026-12-01 | [用 WorkBuddy 提取 B 站视频字幕并生成摘要](articles/2026-12-01-bilibili-subtitle-to-summary.md) | 字幕 / 摘要 |
```

按日期倒序排列，最新的在最上面。
