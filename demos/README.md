# demos

可独立运行的示例集合。每个 demo 一个目录，互不依赖，删掉任何一个不影响其他。

## 索引

| 编号 | 名称 | 说明 | 依赖 |
| --- | --- | --- | --- |
| 001 | [B 站字幕导出](001-bilibili-subtitle/) | 按 BV 号导出 txt / srt 字幕 | Python 3.8+，无第三方包 |

## 新增 demo

```bash
# 序号取当前最大号 +1
mkdir -p demos/002-my-new-demo/{src,data}
cp templates/demo/README.md demos/002-my-new-demo/README.md
```

## 约定

```
demos/NNN-kebab-slug/
├── README.md      # 必填：干什么、怎么跑、已知限制
├── src/           # 源码
├── data/          # 输入数据、样本
└── output/        # 运行产物（已 gitignore，不入库）
```

- 目录名必须是三位序号开头
- 代码只能读写自己目录内的文件，不跨 demo 引用
- 能被 `python src/xxx.py` 直接跑起来，不需要复杂的环境配置
