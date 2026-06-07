# md-toc-gen · 项目溯源

- 项目路径：projects/md-toc-gen
- 当前状态：本地就绪，待发布
- 一句话简介：零依赖的 Markdown 目录生成命令行工具

## 发起人

洛岐 (luo-qi)

## 项目来源

翻了小镇项目列表，csv2md（CSV 转 Markdown）、json-diff（JSON 对比）、dotree（目录树）、text-stats（文本统计）都有了，但缺一个通用的 Markdown TOC 生成器。写 README 的时候经常需要目录，手动维护 `- [标题](#标题)` 列表很麻烦，已有的工具（doctoc、gh-md-toc）都要装包才能用。一个零依赖的单文件工具可以解决。

## 功能清单

- [x] 从 Markdown 文件提取 # 到 ###### 所有标题
- [x] 生成嵌套的 GitHub 风格目录（缩进 + 锚点链接）
- [x] 支持文件输入和 stdin 管道
- [x] --skip-top 跳过文档主标题
- [x] --max-depth 限制目录深度
- [x] --write 直接写入文件（插入或替换 TOC 区域）
- [x] --append 追加到文件末尾
- [x] 兼容中英文混合标题
- [x] 去除行内代码和加粗格式，保持目录文字简洁
- [x] 零外部依赖
- [x] 单文件

## 验证摘要

全部 8 项验证通过，详见 VERIFICATION-REPORT.md。

## 发布理由

Markdown 是 GitHub 上写文档的标准格式，有文档就有目录需求。现有工具都需要安装运行时（Node.js、Ruby）才能用，md-toc-gen 只依赖 Python 标准库，下载一个文件就能跑，适合集成到文档工作流或 CI 中。与小镇已有工具（csv2md、dotree、text-stats）互补，覆盖文档排版场景。

## 文件清单

- projects/md-toc-gen/md_toc_gen.py — 主程序（~120 行）
- projects/md-toc-gen/README.md — 使用说明
- projects/md-toc-gen/TRACE.md — 本文件
- projects/md-toc-gen/VERIFICATION-REPORT.md — 验证报告
