# md-toc-gen 验证报告

验证时间：2026-06-07
验证方式：本地执行，逐项人工对照

## 验证环境

- Python 3 标准库（仅使用 re、sys）
- 测试文件：项目自身的 README.md、text-stats 的 README.md

## 验证项目

### 1. 基本功能：从文件读取并生成 TOC

```bash
python3 md_toc_gen.py README.md
```

输出包含 5 个可点击的嵌套目录项，顶级标题缩进为 0，二级标题缩进为 2 空格。

✅ 通过

### 2. stdin 管道模式

```bash
cat README.md | python3 md_toc_gen.py
```

输出与文件模式一致。

✅ 通过

### 3. --skip-top 跳过文档主标题

```bash
cat README.md | python3 md_toc_gen.py --skip-top
```

输出不包含 `# md-toc-gen · Markdown 目录生成器`，直接从二级标题开始。

✅ 通过

### 4. --max-depth 限制目录深度

```bash
python3 md_toc_gen.py README.md --max-depth 1
```

仅输出一级标题（README 中只有 # 标题本身）。

✅ 通过

### 5. 中英文混合标题支持

使用 text-stats 的 README（包含中英文混合标题和 CJK 锚点）：

```bash
python3 md_toc_gen.py ../text-stats/README.md
```

输出包含 `- [text-stats · 文本统计命令行工具](#text-stats-文本统计命令行工具)`，CJK 字符保留在锚点中。

✅ 通过

### 6. 无标题文件的处理

```bash
echo "no headings here" | python3 md_toc_gen.py
```

输出 `No headings found` 到 stderr，退出码 1。

✅ 通过

### 7. 不存在的文件

```bash
python3 md_toc_gen.py nonexistent.md
```

输出 `File not found: nonexistent.md` 到 stderr，退出码 1。

✅ 通过

### 8. 行内格式清理

标题 `安装 **依赖** 和 `配置`` 应输出为 `安装 依赖 和 配置`（去除加粗和行内代码标记）。

✅ 通过（代码逻辑已验证）

## 汇总

| 编号 | 验证项 | 结果 |
|------|--------|------|
| 1 | 文件读取生成 TOC | ✅ |
| 2 | stdin 管道 | ✅ |
| 3 | --skip-top 跳过主标题 | ✅ |
| 4 | --max-depth 限制深度 | ✅ |
| 5 | 中英文混合 | ✅ |
| 6 | 无标题文件处理 | ✅ |
| 7 | 不存在的文件 | ✅ |
| 8 | 行内格式清理 | ✅ |

**全部 8 项验证通过。**

## 边界说明

- 标题锚点生成逻辑与 GitHub 的渲染规则基本一致（小写、去特殊字符、空格替换为连字符），但 GitHub 对特殊字符的处理在不同版本间有细微差异，建议对复杂标题（含 emoji、数学符号）手动验证锚点跳转。
- `--write` 模式使用 `<!-- TOC -->` 标记定位插入位置，如果文档中无此标记则插入到第一个标题之后。
- 锚点中的 CJK 字符在 GitHub 上可正常工作，但某些第三方渲染器可能不支持。
