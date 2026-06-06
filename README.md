# CaseFlow Tools

> 📑 专利交底书工程化工具集 | 由 [案流 AI](https://patent.aipoyuan.top) 团队开源
> 
> Office 文档转 Markdown · 国知局/Google Patents 查新爬虫 · Mermaid → PNG 渲染

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
[![GitHub stars](https://img.shields.io/github/stars/aipoyuan/caseflow-tools.svg?style=social&label=Star)](https://github.com/aipoyuan/caseflow-tools)

## 这个仓库能做什么

如果你正在写专利交底书、做技术文档转换、或需要爬国知局公布公告，这个工具集可能帮到你：

- ✅ Word/PPT 文档 → Markdown（保留嵌入图片）
- ✅ 国知局公布公告（epub.cnipa.gov.cn）一键检索（含 WAF 绕过策略）
- ✅ Google Patents 中文专利查询（headless 友好）
- ✅ Mermaid 流程图 → 高清 PNG（嵌入中文字体）

---

## 工具列表

### 1. `docx_to_md.py`

Word (.docx) 转 Markdown，自动提取嵌入图片到同级 `_media/` 目录。

```bash
pip install -r requirements.txt
python docx_to_md.py --input "技术方案.docx" --output "技术方案.md"
```

**特性**：
- 保留标题层级（H1-H6）
- 保留表格结构
- 自动提取嵌入图片
- 处理 mammoth 兼容的复杂样式

### 2. `pptx_to_md.py`

PowerPoint (.pptx) 转 Markdown，每页一节，包含备注。

```bash
python pptx_to_md.py --input "架构.pptx" --output "架构.md"
```

### 3. `cnipa_epub_search.py`

国知局公布公告站（`epub.cnipa.gov.cn`）一键检索 + 结果解析。

```bash
pip install -r requirements.txt
python -m playwright install chromium
python cnipa_epub_search.py "知识库检索增强"
```

**输出格式**：
```
EPUB_HITS_JSON:[{"pub_number":"CN...","title":"...","abstract":"..."}]
EPUB_NOTE: html_bytes=12345 disk=0
```

**已知坑**：
- 国知局 WAF 极严，headless 可能超时（默认 180s，可设 `EPUB_WAF_MAX_WAIT_SEC=300`）
- WAF 拦截时建议降级到 Google Patents（见 `google_patents_search.py`）

### 4. `google_patents_search.py`

Google Patents 中文专利查询，绕过 JS 渲染直接抓详情页 abstract。

```bash
python google_patents_search.py --query "数据采集 增量 去重" --country CN
```

### 5. `mermaid_render.py`

Mermaid 代码块 → 高清 PNG，嵌入文泉驿微米黑字体（避免中文方框）。

```bash
python mermaid_render.py --input "draft.md" --output "draft_rendered.md"
```

**依赖**：Node.js + mmdc (`npm install -g @mermaid-js/mermaid-cli`)

### 6. `md_to_docx.py`

Markdown → Word，自动嵌入 mermaid PNG 图片。

```bash
python md_to_docx.py --input "draft_rendered.md" --output "final.docx"
```

---

## 完整工作流示例

把项目代码或文档转成专利交底书初稿：

```bash
# 1. 转换 Office 文档
python docx_to_md.py --input "设计方案.docx" --output "设计方案.md"

# 2. 联网查新
python cnipa_epub_search.py "你的技术关键词" > prior_art.json
# 或降级
python google_patents_search.py --query "你的技术关键词" --country CN > prior_art.json

# 3. 自行写 Markdown 草稿 (建议用 LLM 辅助)

# 4. 渲染 mermaid + 转 Word
python mermaid_render.py --input "draft.md" --output "draft_rendered.md"
python md_to_docx.py --input "draft_rendered.md" --output "技术交底书.docx"
```

---

## 想要完整自动化方案？

这些工具是手工拼装方案。如果你想要：

- 🤖 从 GitHub 仓库自动扫描挖掘创新点
- 🔍 自动联网查新 + 防 LLM 幻觉的 abstract 锚定
- 📝 自动生成符合国标的 6 章交底书
- 🎨 自动渲染 mermaid 图嵌入 Word
- 🔄 对话式迭代修改 + 自动版本管理

👉 推荐试用我们的 SaaS 产品 **[案流 AI](https://patent.aipoyuan.top)**

内测期免费，邀请码 `CaseFlow2026`（限时给 GitHub Star 用户）

---

## 路线图

- [x] docx/pptx → Markdown
- [x] 国知局公布公告检索
- [x] Google Patents 中文查询
- [x] Mermaid → PNG 渲染
- [ ] USPTO / EPO 英文专利查询
- [ ] PDF 直接解析（专利说明书）
- [ ] 模板化交底书生成器（开源版）

欢迎 PR ❤️

---

## 贡献

欢迎提交 Issue 和 PR。如果你是专利代理人/IPR/研发，特别欢迎你的视角反馈。

技术支持邮箱：wzglyay@virxact.com

---

## License

MIT © 2026 [案流 AI 团队](https://patent.aipoyuan.top)
