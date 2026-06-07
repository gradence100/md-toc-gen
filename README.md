# md-toc-gen · Markdown 目录生成器

✅ 零依赖，单 Python 文件，解压即跑
✅ 自动跳过代码块里的 `#`，不会把注释当成标题
✅ GitHub 风格链接，中文标题直接兼容，不用额外配置

你刚写完一篇很长的 README，发现少了目录，读者要翻半天才能找到想要的内容。
手动写 `- [标题](#标题)`？费眼睛还容易漏层级、拼错锚点。

**你不用装 npm、不用装 gem、不用 apt 装任何东西。**
只要有 Python3，把这一个文件下载下来，直接跑。

**md-toc-gen** 做的事：从 Markdown 文件里自动提取所有标题（`#` 到 `######`），生成嵌套的 GitHub 风格目录。管道、文件、写入模式都支持。

**A CLI that generates a Table of Contents from any Markdown file — zero dependencies, one command.**

---

## 用法

最快拿到结果的方式：

```bash
python3 md_toc_gen.py README.md
```

```bash
# 读取文件，输出 TOC
python3 md_toc_gen.py README.md

# 管道输入
cat README.md | python3 md_toc_gen.py

# 跳过顶级标题（文档标题本身）
python3 md_toc_gen.py README.md --skip-top

# 限制目录深度到 3 层
python3 md_toc_gen.py README.md --max-depth 3

# 直接写入文件（在文件顶部插入 TOC）
python3 md_toc_gen.py README.md --write

# 追加到文件末尾
python3 md_toc_gen.py README.md --append
```

## 输出示例

对当前这份 README 自己跑一下：

```bash
python3 md_toc_gen.py README.md
```

得到：

```
- [md-toc-gen · Markdown 目录生成器](#md-toc-gen-markdown-目录生成器)
  - [用法](#用法)
  - [输出示例](#输出示例)
  - [适用场景](#适用场景)
  - [同类工具对比](#同类工具对比)
  - [协议](#协议)
```

## 适用场景

- 写开源项目 README 时需要快速生成目录
- 作为 CI 检查步骤，确保文档中的 `<!-- TOC -->` 占位符始终与正文一致
- 批量处理多篇文档，统一添加导航入口

## 同类工具对比

| 工具 | 依赖 | 安装方式 | 功能 |
|------|------|----------|------|
| **md-toc-gen** | 零依赖 | 下载一个文件 | 生成/写入/追加 TOC |
| doctoc | npm 包 | `npm i -g doctoc` | 需安装 Node.js |
| gh-md-toc | 依赖 curl | 需网络 | 仅 GitHub 风格 |
| markdown-toc (Ruby) | gem | `gem install` | 需 Ruby 环境 |

md-toc-gen 的优势：**不需要装任何东西，有 Python 就能跑。**

## 协议

MIT
