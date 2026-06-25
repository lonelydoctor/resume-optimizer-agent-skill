# resume-optimizer-agent-skill

[![CI](https://github.com/lonelydoctor/resume-optimizer-agent-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/lonelydoctor/resume-optimizer-agent-skill/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![Local first](https://img.shields.io/badge/local--first-no%20telemetry-16a34a.svg)](https://github.com/lonelydoctor/resume-optimizer-agent-skill)

> Standalone-ready module from the [CareerKit-CN](https://github.com/lonelydoctor/CareerKit-CN) suite — the **optimize** step.

Diagnose and optimize an **existing** resume with transparent scoring rules and built-in role templates. Instead of generic grammar checks, this skill scores a resume across six hiring dimensions, matches it to one of **63 role templates (≈12 in-depth playbooks + ≈51 extension skeletons)**, runs ATS keyword analysis against a job description, explains which real hiring gate each issue affects, builds an Evidence Matrix from JD requirements to resume proof, and renders an **HTML visual diagnostic report with an SVG radar chart and action plan** — alongside a dialogue report and an optimized resume.

**Who it's for:** experienced candidates (社招 / 跳槽) whose applications aren't getting responses and who want concrete, prioritized fixes.

## Install

From this folder (Python 3.9+):

```bash
git clone https://github.com/lonelydoctor/resume-optimizer-agent-skill.git
cd resume-optimizer-agent-skill
python3 -m pip install -r requirements.txt
```

Dependencies are pure-Python and local: `pdfplumber` (parse PDFs), `python-docx` (parse DOCX), `PyYAML` (read the template registry).

## Example

Parse a resume file, then generate the HTML visual report from a diagnosis JSON:

```bash
# 1. Extract text from an uploaded resume
python3 scripts/parse_resume.py ./resume.pdf

# 2. Render the visual diagnostic report (radar chart + score cards) from diagnosis data
python3 scripts/generate_visual_report.py tests/fixtures/sample_diagnosis_en.json ./report.html
```

Both scripts take **positional** arguments (`parse_resume.py <file>` and `generate_visual_report.py <diagnosis.json> <out.html>`).

## Inputs & outputs

**Inputs**
- An existing resume — pasted text, or an uploaded `PDF` / `DOCX` / `TXT`
- Optional: a target job description (JD) for ATS keyword matching

**Outputs (all three, every run)**
1. **Dialogue diagnostic report** (natural-language Markdown)
2. **HTML visual report** — six-dimension SVG radar chart, score cards, issue breakdown, hiring-gate explanation, Evidence Matrix, top-five action plan, ATS keyword analysis (shown only when a JD is provided)
3. **Optimized resume** (Markdown, resume content only)

The six scoring dimensions: **专业吻合度 · 内容完整度 · 阅读效率 · 业绩证明度 · 稳定性 · 背书与潜力**.

## Key files

| Path | Purpose |
| --- | --- |
| [`SKILL.md`](SKILL.md) | Coze skill manifest |
| [`scripts/parse_resume.py`](scripts/parse_resume.py) | Extract text from PDF/DOCX/TXT |
| [`scripts/generate_visual_report.py`](scripts/generate_visual_report.py) | Build the HTML report with the SVG radar chart |
| [`scripts/merge_templates.py`](scripts/merge_templates.py) | Merge new role templates into the registry |
| [`assets/templates/template-registry.yaml`](assets/templates/template-registry.yaml) | 63 role-family templates (≈12 deep + ≈51 skeleton) |
| [`references/scoring-framework.md`](references/scoring-framework.md) | Six-dimension scoring rubric |

## Known limitations

- **ATS keyword analysis requires a JD.** Without one, the ATS card is hidden in both the dialogue and HTML reports (kept consistent on purpose).
- **Evidence gaps are not filled for you.** If the resume cannot prove a JD requirement, the report emits a follow-up question or placeholder instead of inventing a claim.
- **Image / scanned PDFs can't be parsed.** `parse_resume.py` returns an error for scanned files; paste the text instead.
- **No content is invented.** Missing data is flagged with `【占位符】` for the user to fill in; the optimizer never fabricates companies, metrics, or credentials.

## On Coze

This folder is a self-contained Coze skill; upload it (or its [`SKILL.md`](SKILL.md)) to the platform, or run the scripts standalone as shown above.

---

### 中文说明

基于透明评分规则与内置岗位模板的简历**诊断与优化**技能：六维度评分、63 套岗位模板（约 12 套深度 playbook + 约 51 套扩展骨架）、按 JD 做 ATS 关键词分析，并把问题解释到 HR 首筛、ATS/JD 匹配、技术可信度、产品/业务影响、稳定性、背书潜力等真实招聘门槛；同时输出 Evidence Matrix，把岗位要求映射到简历证据和面试故事。每次输出三件套：对话区诊断报告 + HTML 报告 + 优化后的简历（Markdown）。技能内容面向中国求职市场，以中文输出；严禁编造经历，缺失信息用 `【占位符】` 标注。
