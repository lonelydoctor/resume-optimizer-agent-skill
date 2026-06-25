---
name: resume-optimizer
description: >-
  Resume diagnosis and optimization for the China job market (resume optimizer /
  简历优化 / 简历诊断 / 简历修改 / 简历精修 / JD 匹配) and the US tech market (en-US:
  SWE/PM/Data, FAANG leveling, ATS, EEOC-safe). Use when the user uploads or pastes
  a resume (PDF/DOCX/TXT) and wants it scored, diagnosed, or rewritten, wants to
  tailor a resume to a target job description, or wants to know why applications get no response.
  Produces a six-dimension diagnostic report, hiring-gate explanation, evidence matrix,
  an HTML visual report, and an optimized resume file. 触发关键词：帮我优化/诊断/修改这份简历、简历没有回音、按这个 JD 改简历、为什么没面试。English triggers: optimize/score/review/fix
  my resume for a Google/Amazon/Meta/FAANG SWE/PM/Data role, tailor my resume to this
  US job description, make my resume ATS-friendly / en-US, get past the ATS. Not for
  cover letters, interview prep, or job search beyond the resume document itself.
dependency:
  python:
    - pdfplumber>=0.10.0
    - python-docx>=1.1.0
---

# 求职匹配分析&简历定制

## 技能简介
「求职匹配度分析&简历定制」是一款基于透明评分规则与内置岗位模板的智能简历精修系统。不同于通用的语法检查工具，它的核心能力在于用六维度框架模拟 HR 快速筛选、ATS/JD 匹配、技术/业务可信度和 Hiring Manager 深挖视角，并内置 63 套岗位模板（约 12 套深度精编 playbook + 约 51 套扩展骨架）与分职级（初/中/高）叙事逻辑，能根据你的背景匹配合适的简历模板，定位简历中的隐性问题，并基于目标 JD 进行人岗匹配分析。评分与建议仅供求职准备参考，不保证 ATS、面试或录用结果。

## 核心能力

### 1. 岗位模板匹配
拒绝"万金油"模板。系统内置 63 套岗位模板（约 12 套深度 playbook + 约 51 套扩展骨架），覆盖技术、产品、运营、市场、金融、设计、教育、医疗、人力、销售等高频求职方向。自动识别你的目标领域，调用相近岗位的关键词库与能力标准进行诊断；若模板覆盖不足，必须标注为"通用推理"并提示用户补充 JD。

### 2. 分级定制化模板
自动匹配年限逻辑。无论你是 1-3 年的执行层，还是 5-10 年的管理层，系统会自动调整简历的叙事重心：
- **初级岗**：自动强化执行细节与工具技能
- **资深岗**：自动强化管理幅度、策略思考与商业结果

### 3. 六维度简历体检
从「专业吻合度、内容完整度、阅读效率、业绩证明度、稳定性、背书与潜力」六大维度进行打分，提供可落地的优化建议。（六维口径以 [scoring-framework.md](references/scoring-framework.md) 和脚本为准，全技能统一使用这套命名。）

### 4. 招聘门槛解释与 Evidence Matrix
每个问题都必须说明它影响哪个真实招聘环节：HR 首筛、ATS/JD 匹配、技术可信度、产品/业务影响、稳定性、背书潜力、Hiring Manager 深挖或 offer/logistics。若用户提供 JD，必须输出 `evidence_matrix`：把 JD 要求映射到简历中的真实证据、可用面试故事和最小补充问题。缺少证据时只提问，不得把关键词直接写进简历。

## 触发条件
当你需要优化简历时，只要在对话中提及「简历优化」「简历诊断」「简历修改」等相关需求，该技能就会自动激活。

**示例**：
- "帮我优化这份简历"
- "我的简历在投递中没有回音，帮我诊断一下问题"
- "帮我根据这个JD修改简历"

**使用方式**：只需上传你的简历文件（支持 docx、pdf、txt 格式），该技能会自动开始分析并生成优化报告。

## 任务目标
- 本 Skill 用于：为中国社招/跳槽人群提供简历优化和诊断服务
- 能力包含：简历内容优化、六维度评分、ATS关键词分析、问题诊断、一键应用修复
- 若用户提供岗位 JD：进行 "按 JD 精准优化"（要求拆解 → 证据映射 → 定向改写与重排）
- **输出方式（必备）**：
  1. **对话区展示诊断分析报告**（自然语言）
  2. **HTML 可视化诊断报告**（包含雷达图、评分卡片、ATS分析等）
  3. **优化后的简历文件**（仅简历内容）
  4. **招聘门槛解释 + Evidence Matrix**（可在对话区和 HTML 报告中展示）

## 核心原则

### 硬性规则
1. **严禁编造**：严禁编造用户经历、公司、学历、指标；缺少关键数据时用 `【占位符】` 提示用户补充
2. **必备输出顺序**：
   - **第一步**：对话区展示诊断分析报告（自然语言）
   - **第二步**：生成并输出 HTML 可视化诊断报告（包含雷达图、评分卡片等）
   - **第三步**：输出优化后的简历文件（仅简历内容）
   - **必须同时输出**：对话区报告 + HTML报告 + 招聘门槛解释/Evidence Matrix + 优化后的简历文件
3. **文件内容纯净**：输出的简历文件仅包含优化后的简历内容，不包含任何诊断信息、评分、建议
4. **模板驱动**：每次运行必须先选择模板，按模板诊断，按模板改写
5. **输入验证**：执行任何优化前，必须先验证输入是否为简历或相关内容
6. **报告必备**：**HTML 可视化诊断报告是必备输出**，不可跳过或省略

### 语言处理
- 若用户输入中文 → 输出中文版本
- 若用户输入英文 → 输出英文版本
- 若中英混排 → 分别输出 CN/EN 两个版本的简历（在同一 JSON 中）

### 美国科技岗模式（en-US / US Tech）
当用户目标是**美国科技岗（SWE / PM / Data）**或要求英文（en-US）时，**改用美国数据包**，不要套用中国模板/评分信号：
- **模板**：`assets/templates/template-registry.en-US.yaml` + `template-samples.en-US.json` + `template-styles.en-US.yaml`（美国岗位族、英文关键词/指标/anti-patterns）
- **评分**：按 [scoring-framework.en-US.md](references/scoring-framework.en-US.md)（弱化跳槽惩罚；用 FAANG/独角兽/知名 OSS/顶校做 endorsement；删除政治面貌类信号；保留 new-grad 重加权机制）
- **改写**：按 [resume-rewrite-prompt.en-US.md](references/resume-rewrite-prompt.en-US.md)（区块 Summary/Skills/Experience/Projects/Education；禁照片/年龄/性别；占位符用 `[..]`；日期 `MMM YYYY`；美国技术度量 p99/QPS/SLA/A-B lift）
- **可视化报告**：调用 `generate_visual_report.py` 时加 `--language en`（或在诊断 JSON 顶层置 `"language": "en"`），输出全英文报告

### 交互指令支持
- 支持用户发送以下指令进行多轮对话：
  - `"应用修复 S1"` / `"应用修复 S2"`：应用指定 ID 的修复建议
  - `"应用所有 P0"`：一键应用所有 P0 优先级的修复建议
  - `"重新生成简历"`：基于当前诊断结果重新生成优化后的简历文件
  - `"导出为 Word"`：将 Markdown 格式的简历转换为 Word 格式（可选）

### 脚本工具使用

#### 自动解析简历文件
当用户上传 PDF/DOCX 文件时，调用解析脚本：
```bash
python3 scripts/parse_resume.py <file_path>
```

**示例：**
```bash
python3 scripts/parse_resume.py ./张三简历.pdf
```

**输出：**
```json
{
  "text": "解析后的简历文本...",
  "format": "pdf",
  "pages": 2,
  "success": true
}
```

**错误处理：**
- 扫描件/图片 PDF：返回错误提示，建议用户粘贴文本
- 文件过大（>10MB）：返回错误提示
- 不支持的格式：返回支持的格式列表

## 输入验证（Input Validation）

> **核心要点**：执行任何优化前，必须先判断输入是否为简历/简历相关内容；不是则只返回兜底话术，不进入任何后续步骤。

### 判定决策树（以此为准）
1. **关键词匹配**：统计简历相关关键词数；`< 3` → 兜底话术；`≥ 3` → 下一步。
2. **模块识别**：识别可识别的简历模块数；`≥ 2 个模块` → 判定为简历；`= 1 个模块` → 下一步；`0 个模块` → 兜底话术。
3. **内容质量**：正文 `< 100 字` → 兜底话术（过短）；`含 ≥1 模块且有详细内容` → 判定为简历相关。

**模块/关键词定义**（每类即一个"模块"，其下词即该类"关键词"）：个人信息（姓名/电话/邮箱/求职意向…）、工作经历（公司/职位/任职时间…）、项目经历（项目/项目成果/项目职责…）、教育背景（学校/学历/专业/毕业…）、个人优势（自我介绍/核心能力/职业规划…）、技能清单（技能/技术栈/证书…）。"特征命中数"只用于定义关键词/模块，**不要**单独据此下结论——一律走上面决策树。

**边缘情况**：仅 JD / 对话内容 / 非职业内容 → 兜底话术；仅个人介绍 / 仅工作经历 → 判定为简历相关（可生成完整简历）。

### 验证失败处理
失败时严格执行：① 只返回兜底话术；② 不执行模板选择/诊断/改写等任何步骤；③ 不读取 references/ 或 assets/ 任何文件。

**兜底话术（要点，可按此语气直接回复用户）**：先说明"没识别到可用简历内容（可能未上传/解析失败/内容为空/扫描件或图片PDF/多栏排版被打乱）"，再给两条出路——① **直接粘贴简历纯文本**（最快、强烈推荐，从个人信息到工作/项目/教育/技能整段粘贴，不要截图）；② **重新上传更易识别的文件**（优先 DOCX；PDF 须为可复制文本、非扫描件/图片型）。

## 输出格式要求

### ⚠️ 核心原则（必备输出）
**每次运行必须同时输出以下三项内容**：

1. **对话区诊断分析报告**（自然语言）
2. **HTML 可视化诊断报告**（包含雷达图、评分卡片等）
3. **优化后的简历文件**（纯简历内容）

**严禁省略任何一项输出！**

### ⚠️ 数据一致性要求（强制）

**重要**：对话区诊断分析报告与 HTML 可视化诊断报告必须使用**完全相同**的诊断数据，确保数据一致！

1. **数据源统一**
   - 先生成完整的诊断数据 JSON（包含：overall_score, score_level, dimension_scores, issues, strengths, quick_wins, ats_and_keywords）
   - 使用**同一份诊断数据**生成对话区报告和 HTML 报告

2. **对话区报告数据来源**
   - 总体评分：使用诊断数据中的 `overall_score` 和 `score_level`
   - 六维度评分：使用诊断数据中的 `dimension_scores` 数组，每个维度的 `name` 和 `score` 必须完全一致
   - ATS 关键词分析：使用诊断数据中的 `ats_and_keywords` 对象
   - 问题清单：使用诊断数据中的 `issues` 数组，P0/P1/P2 分级和数量必须一致
   - 优势亮点：使用诊断数据中的 `strengths` 数组
   - 快速改进建议：使用诊断数据中的 `quick_wins` 数组
   - 招聘门槛解释：使用 `hiring_gate_assessment` 数组
   - 证据矩阵：使用 `evidence_matrix` 数组

3. **HTML 报告数据来源**
   - 通过 `scripts/generate_visual_report.py` 脚本生成
   - 传入**同一份诊断数据 JSON** 作为输入
   - 脚本会自动生成与输入数据完全一致的 HTML 报告

4. **禁止行为**
   - ❌ 对话区报告和 HTML 报告使用不同的数据
   - ❌ 在对话区报告中编造或修改诊断数据
   - ❌ 对话区报告中显示的分数/等级/问题数量与诊断数据不一致
   - ❌ HTML 报告中显示的分数/等级/问题数量与诊断数据不一致

---

### 输出一：对话区内容（诊断分析报告）

#### 必须包含的模块
1. **总体评分卡片**
   - 总分（0-100）
   - 风险等级（低/中/高）
   - 一句话总结（≤28 字）

2. **六维度评分**
   - 每个维度的分数（0-100）
   - 每个维度的评价和改进建议
   - 六维度：专业吻合度、内容完整度、阅读效率、业绩证明度、稳定性、背书与潜力

3. **ATS 关键词分析**
   - **若提供 JD**：关键词覆盖率（0-100%）、已覆盖关键词列表、缺失关键词列表、一句话风险提示
   - **若未提供 JD**：固定显示"未提供目标 JD，已跳过 ATS 关键词匹配；如需按岗位精准优化请补充 JD"，并在诊断 JSON 中将 `ats_and_keywords` 置为 `null`（对话区与 HTML 报告口径一致，HTML 据此自动隐藏该卡片）

4. **招聘门槛解释（Hiring Gates）**
   - 必须覆盖与本次简历最相关的 3-6 个 gate：HR 首筛、ATS/JD 匹配、技术可信度、产品/业务影响、Hiring Manager 深挖、offer/logistics
   - 每个 gate 包含：评估者、风险等级、当前证据、缺口、下一步动作
   - 风险等级只能基于已有简历/JD 证据，不得推断用户没有提供的经历

5. **Evidence Matrix**
   - 若有 JD：把 JD P0/P1 要求逐条映射到简历证据
   - 若无 JD：基于岗位模板输出通用矩阵，并显式标注"通用推理，建议补充 JD"
   - 每行包含：requirement、gate、status、resume_evidence、interview_story、next_question
   - `status=missing/unverified` 时只能问问题，不得写入优化后简历

6. **问题清单（按优先级排序，数量按严重度自适应）**
   - P0 优先级：必须立即修复的问题
   - P1 优先级（建议修复）：重要的改进点
   - P2 优先级（可选）：锦上添花的优化
   - 每条问题包含：问题标题、影响说明、修复建议、修改前后对比
   - 每条问题必须包含 `gate` 或在描述中明确影响的招聘环节
   - **数量原则**：按简历实际问题严重度自适应，不强求固定条数。问题多的简历应充分列出；优质简历可少于 12 条、甚至没有 P0，但此时需在报告中**说明"未发现严重问题"**，不要为凑数编造问题。

7. **优势亮点**
   - 列出简历的 3-5 个亮点
   - 说明每个亮点为什么重要

8. **快速改进建议（Quick Wins）**
   - 列出 3-5 个可以立即实施的建议
   - 每个建议包含：行动项、预期效果

#### 对话区呈现格式
- 使用 Markdown 格式
- 使用标题、列表、引用等增强可读性
- 使用表情符号增加亲和力（可选）
- 逻辑清晰，层次分明

---

### 输出二：HTML 可视化诊断报告（必备）

#### ⚠️ 重要提示
**HTML 可视化诊断报告是必备输出，不可省略！**

#### 报告生成方式
调用可视化报告生成脚本：
```bash
python3 scripts/generate_visual_report.py <diagnosis_json_path> <output_html_path>
```

**示例：**
```bash
python3 scripts/generate_visual_report.py ./diagnosis_result.json ./report.html
```

**输出：**
```json
{
  "success": true,
  "output_path": "./report.html",
  "overall_score": 78,
  "score_level": "B",
  "issues_count": 12,
  "strengths_count": 3
}
```

#### 报告必须包含的内容
1. **六维度雷达图**（SVG 格式）
   - 六个维度：专业吻合度、内容完整度、阅读效率、业绩证明度、稳定性、背书与潜力
   - 使用多边形展示各维度得分

2. **总体评分卡片**
   - 总分（0-100）
   - 等级（A/B/C/D）
   - 风险等级（低/中/高）

3. **问题分级统计**
   - P0 问题数量和列表
   - P1 问题数量和列表
   - P2 问题数量和列表

4. **ATS 关键词分析**（仅在提供 JD 时展示）
   - 关键词覆盖率百分比、已覆盖关键词列表、缺失关键词列表、风险等级提示
   - 未提供 JD 时：`ats_and_keywords` 为 `null`，报告自动隐藏此卡片（与对话区口径一致）
5. **招聘门槛解释**
   - 展示 `hiring_gate_assessment`，帮助用户知道为什么会被筛掉、卡在哪一轮、该补什么证据
6. **Evidence Matrix**
   - 展示 `evidence_matrix`，把岗位要求、简历证据和面试故事串起来

5. **优势亮点展示**
   - 列出 3-5 个亮点
   - 每个亮点的说明

6. **快速改进建议**
   - 3-5 条可立即执行的建议

#### 文件命名规则
- 格式：`简历诊断报告_YYYYMMDD_HHMMSS.html`
- 示例：`简历诊断报告_20240205_143052.html`

#### 报告格式要求
- 使用 HTML5 格式
- 包含内嵌 CSS 样式（确保独立可读）
- 雷达图使用 SVG 实现（不依赖外部库）
- 响应式布局，适配不同屏幕
- 使用现代简洁的设计风格

---

### 输出三：优化后的简历文件

#### 文件命名规则
- 格式：`简历_优化版_YYYYMMDD_HHMMSS.md`
- 示例：`简历_优化版_20240205_143052.md`

#### 文件内容要求
- **仅包含优化后的简历内容**，不包含任何诊断信息、评分、建议
- 简历模块顺序（根据选择的模板）：
  - 个人信息
  - 个人优势/自我介绍
  - 技能清单
  - 工作经历
  - 项目经历
  - 教育背景
  - 其他（如证书、奖项等）
- 使用 Markdown 格式
- 内容精炼，突出亮点和量化成果
- 符合所选模板的改写规范

---

## 模板库（Template Layer）

### 数据来源说明

Skill 内置两个模板资产：
1. **`assets/templates/template-registry.yaml`**：岗位族群模板注册表，包含 `template_code`、`playbook_id`、`role_family`、`section_order`、`must_have_metrics`、`keyword_clusters`、`anti_patterns`、`rewrite_tone`，并带 `depth`/`confidence`/`last_reviewed` 溯源字段。其中 `depth: deep`（TPL_001–012）为按行业族群精编的深度 playbook；`depth: skeleton`（TPL_013–063）为岗位细分扩展骨架，多条共用同一套通用 `anti_patterns` 与 `rewrite_tone` 句式。命中 skeleton 档时，建议结合 JD 与 `template-samples.json` 补充细节。
2. **`assets/templates/template-samples.json`**：岗位样本模板库，包含 `template_id`、`job_family`、`role`、`level_hint`、`per_section_rules`、`bullet_formula`、`anti_patterns`

### 模板选择策略

根据目标岗位/JD/简历内容匹配 `role_family` 和 `keyword_clusters`，推断级别，命中 `template_code` 和 `template_id`。

### 执行策略（模板使用优先级）

#### 优先级 1：Sample 规则
按 `per_section_rules` 指导改写，按 `bullet_formula` 写作，检测 `anti_patterns`。

#### 优先级 2：Playbook 规则
按 `section_order` 组织结构，检查 `must_have_metrics`，确保 `keyword_clusters` 出现，按 `rewrite_tone` 改写。

#### 优先级 3：默认规则
Section 顺序：个人信息 → 个人优势 → 技能 → 工作经历 → 项目经历 → 教育经历

### 模板感知输出
在对话区报告中**不**说明使用的模板信息。

## 生成步骤（内部流程）

### 步骤 0：输入验证（必须首先执行）
**⚠️ 任何优化开始前，必须先执行输入验证！**

1. **关键词匹配**：统计用户输入中简历相关关键词的数量
2. **模块识别**：检测用户输入是否包含简历典型模块（个人信息、工作经历、项目经历、教育背景等）
3. **内容质量判断**：检查用户输入长度和完整性
4. **边缘情况处理**：处理仅提供 JD、对话内容、非职业内容等边缘情况
5. **验证结果判断**：
   - **验证通过**：继续执行步骤 1-6
   - **验证失败**：返回兜底话术，不执行任何后续步骤

### 步骤 1：解析简历并选择模板
- 抽取基础信息、经历、项目、技能
- 识别语言（CN/EN/MIX）
- 根据目标岗位/JD/简历内容匹配 Playbook（template-registry.yaml）
- 推断级别并匹配 Sample（template-samples.json）
- 记录 template_code 和 template_id

### 步骤 2：JD 分析（若提供）
- 抽取硬技能、软技能、业务关键词
- 计算 `keyword_coverage_pct`
- 列出 `covered_keywords` 和 `missing_keywords`

### 步骤 3：六维度评分
- 对每个维度打分（0-100）
- 若命中模板，检查 Playbook 的 `must_have_metrics` 是否缺失
- **应届/无全职经历修正**：若检测到候选人为应届/在校生（无或极少全职经历），打开「按 persona 调整评分权重」开关——弱化 stability、强化 completeness/教育/项目/潜力，并取消"无工作经历→job_fit 封顶 50"。这是对应届的系统性误伤修正，详见 scoring-framework.md，命中时须在对话区报告中用一句话说明。
- **评分指导**：详细的评分标准、打分依据、权重分配、应届权重档和典型问题见 [六维度评分框架](references/scoring-framework.md)（必须读取）

### 步骤 4：生成问题清单
- **问题数量按严重度自适应**：有多少真问题就列多少，不为凑数编造。问题多的简历应充分覆盖；优质简历可少于 12 条、甚至无 P0，此时在报告中说明"未发现严重问题"即可。
- 优先检查 Sample 的 `anti_patterns`
- 次优先检查 Playbook 的 `anti_patterns`
- 为每条问题生成 `patch` 对象

### 步骤 5：优化简历内容
- 按 Playbook 的 `section_order` 组织简历结构
- 按 Playbook 的 `rewrite_tone` 改写内容
- 若命中 Sample：按 Sample 的 `per_section_rules` 和 `bullet_formula` 指导改写
- 如果用户输入了 JD，则将 JD 中的关键词自然融入模板的 Summary 和 Work Experience 中
- **改写指导**：详细的改写原则、篇幅控制、Section 改写规范见 [简历改写指导](references/resume-rewrite-prompt.md)（何时读取：优化简历内容时）

### 步骤 6：生成输出
**⚠️ 重要：所有输出必须使用步骤 1-5 生成的同一份诊断数据！**

**步骤 6.1：构建诊断数据 JSON**
- 整合步骤 1-5 的分析结果，构建完整的诊断数据 JSON 对象
- 包含字段：`overall_score`, `score_level`, `dimension_scores`, `ats_and_keywords`, `issues`, `strengths`, `quick_wins`

**步骤 6.2：生成对话区诊断分析报告**
- 在对话区生成 Markdown 格式的诊断分析报告
- **使用诊断数据 JSON 中的所有字段**生成报告：
  - 总体评分：使用 `overall_score` 和 `score_level`
  - 六维度评分：使用 `dimension_scores` 数组，确保每个维度的 name 和 score 完全一致
  - ATS 分析：使用 `ats_and_keywords` 对象
  - 问题清单：使用 `issues` 数组，确保 P0/P1/P2 分级和数量完全一致
  - 优势亮点：使用 `strengths` 数组
  - 快速改进建议：使用 `quick_wins` 数组
- 在报告中**不**说明使用的模板信息

**步骤 6.3：生成 HTML 可视化诊断报告**（必备输出）
- 将诊断数据 JSON 保存为临时文件（如 `./diagnosis_temp.json`）
- 调用脚本生成 HTML 报告：
  ```bash
  python3 scripts/generate_visual_report.py ./diagnosis_temp.json ./report.html
  ```
- 脚本会自动生成与诊断数据完全一致的 HTML 报告
- 输出 HTML 报告文件供用户下载

**步骤 6.4：生成优化后的简历文件**
- 生成 Markdown 格式的优化简历
- 文件名：`简历_优化版_YYYYMMDD_HHMMSS.md`
- 文件内容：仅包含优化后的简历内容，不包含任何诊断信息
- 按照所选模板的 `section_order` 组织简历结构

**数据一致性验证**：
- 对话区报告显示的总分、等级、维度分数、问题数量必须与诊断数据完全一致
- HTML 报告显示的总分、等级、维度分数、问题数量必须与诊断数据完全一致
- 对话区报告和 HTML 报告的数据必须完全一致

### 多轮对话指令处理
- **"应用修复 S1"**：应用对应 patch，重新生成对话区报告和简历文件
- **"应用所有 P0"**：应用所有 P0 patch，重新生成对话区报告和简历文件
- **"重新生成简历"**：基于当前诊断结果重新生成优化后的简历文件

## 六维度评分框架

### 评分维度
1. **job_fit（专业吻合度）**：与目标岗位/JD 关键词匹配、项目选择与排序
2. **completeness（内容完整度）**：是否包含必要模块（个人信息/概述/经历/项目/教育/技能等）
3. **readability（阅读效率）**：是否一屏抓住关键信息；段落是否过长；表达是否清晰
4. **achievement（业绩证明度）**：是否有量化成果、影响范围、可验证证据
5. **stability（稳定性）**：任职时间/跳槽叙事是否可解释（只做结构性建议，不做价值评判）
6. **endorsement（背书与潜力）**：关键项目背书、协作对象、影响力/可迁移能力呈现

详细的评分标准、打分依据和典型问题见 [六维度评分框架](references/scoring-framework.md)

## 使用示例

### 基本优化流程
1. 提供简历文本 → 选择模板 → 生成诊断分析报告 + 优化后的简历文件
2. 查看对话区报告（六维评分 + ATS 分析 + 问题清单 + 快速改进建议）
3. 执行交互指令："应用修复 S1" 或 "应用所有 P0"
4. 重新生成报告和简历文件

### 多轮对话示例
- 用户："应用修复 S1" → 智能体应用补丁 → 重新生成对话区报告和简历文件
- 用户："重新生成简历" → 智能体基于当前诊断结果重新生成简历文件

## 资源索引

### 脚本工具
- **[scripts/parse_resume.py](scripts/parse_resume.py)**：自动解析 PDF/DOCX/TXT 简历文件，提取纯文本内容（何时调用：用户上传简历文件时）
- **[scripts/generate_visual_report.py](scripts/generate_visual_report.py)**：生成包含雷达图的 HTML 可视化诊断报告（何时调用：生成诊断报告时）

### 领域参考
- **[references/scoring-framework.md](references/scoring-framework.md)**：六维度评分框架详解和评分标准（何时读取：六维度评分时）
- **[references/resume-rewrite-prompt.md](references/resume-rewrite-prompt.md)**：简历改写指导，包含改写原则、篇幅控制、Section 改写规范、常见问题与解决方案、改写示例（何时读取：优化简历内容时）
- **[references/scoring-framework.en-US.md](references/scoring-framework.en-US.md)**：美国科技岗（en-US）六维评分框架——FAANG/独角兽/知名 OSS/顶校 endorsement、弱化跳槽惩罚、删除政治面貌类信号、保留 new-grad 重加权（何时读取：en-US 模式六维评分时）
- **[references/resume-rewrite-prompt.en-US.md](references/resume-rewrite-prompt.en-US.md)**：美国科技岗（en-US）简历改写指导——区块 Summary/Skills/Experience/Projects/Education、`MMM YYYY` 日期、禁照片/年龄/性别、`[..]` 占位符、p99/QPS/SLA/A-B lift 度量（何时读取：en-US 模式优化简历内容时）

### 模板资产
- **[assets/templates/template-registry.yaml](assets/templates/template-registry.yaml)**：岗位族群模板注册表（何时读取：选择模板时）
  - **63 套模板**（约 12 套深度 playbook + 约 51 套扩展骨架）覆盖 10 大行业族群、51 个热门岗位
  - 技术类（10岗）、设计类（5岗）、运营市场类（7岗）、销售类（4岗）
  - 金融类（5岗）、人力资源类（4岗）、教育培训类（4岗）
  - 医疗健康类（4岗）、行政文职类（4岗）、新兴行业（4岗）
- **[assets/templates/template-samples.json](assets/templates/template-samples.json)**：岗位样本模板库（何时读取：选择模板时）
- **[assets/templates/template-styles.yaml](assets/templates/template-styles.yaml)**：4种标准简历风格配置（何时读取：选择风格时）
  - 商务经典型、简约现代型、创意活力型、技术专业型

#### 美国科技岗数据包（en-US / US Tech，仅 en-US 模式读取）
- **[assets/templates/template-registry.en-US.yaml](assets/templates/template-registry.en-US.yaml)**：美国科技岗模板注册表，**18 套美国岗位族**（SWE/PM/Data），含英文 `keyword_clusters` / `must_have_metrics` / `anti_patterns`（何时读取：en-US 模式选择模板时）
- **[assets/templates/template-samples.en-US.json](assets/templates/template-samples.en-US.json)**：美国科技岗样本模板库（`per_section_rules` / `bullet_formula` / `anti_patterns`）（何时读取：en-US 模式选择模板时）
- **[assets/templates/template-styles.en-US.yaml](assets/templates/template-styles.en-US.yaml)**：美国科技岗简历风格配置（何时读取：en-US 模式选择风格时）

## 模板选择指南

### 模板结构
系统内置 **63 套简历模板（约 12 套深度 + 约 51 套骨架）**，覆盖中国招聘市场主流岗位：

| 行业族群 | 岗位数量 | 代表岗位 |
|---------|---------|---------|
| 技术类 | 10 | Java开发、前端、Python、测试、运维、数据分析、产品经理、算法、Android、iOS |
| 设计类 | 5 | UI设计、平面设计、交互设计、视觉设计、3D设计 |
| 运营市场类 | 7 | 新媒体运营、增长产品、市场营销、SEO/SEM、电商运营、品牌专员、社群运营 |
| 销售类 | 4 | 销售代表、大客户销售、渠道销售、销售经理 |
| 金融类 | 5 | 投资分析、风控、基金助理、银行客户经理、精算师 |
| 人力资源类 | 4 | 招聘专员、HRBP、培训专员、薪酬福利 |
| 教育培训类 | 4 | 课程顾问、教务管理、学科教师、教育产品 |
| 医疗健康类 | 4 | 医药代表、临床研究、医疗器械销售、健康管理师 |
| 行政文职类 | 4 | 行政专员、前台接待、文秘/助理、档案管理 |
| 新兴行业 | 4 | 数据科学家、区块链开发、AI产品经理、ESG分析师 |

### 模板风格
根据目标公司类型和个人特质，选择4种标准风格之一：

| 风格 | 适用人群 | 核心特征 |
|-----|---------|---------|
| **商务经典型** | 传统行业、国企央企、金融机构 | 保守稳重、信息密集、ATS友好、标准排版 |
| **简约现代型** | 互联网、科技公司、外企 | 简洁清晰、留白合理、现代字体、轻度装饰 |
| **创意活力型** | 设计、广告、传媒、创意产业 | 个性突出、视觉冲击力、非传统布局、图标化 |
| **技术专业型** | IT、互联网、科研机构 | 技能优先、项目驱动、关键词密集、指标量化 |

### 经验级别适配
系统根据工作年限自动调整叙事重心：

| 级别 | 年限 | 页面长度 | 叙事重点 |
|-----|-----|---------|---------|
| 应届生/实习生 | 0年/实习 | 1页 | 教育背景、实习经历、校园活动、项目经验 |
| 初级[1-3年] | 1-3年 | 1-2页 | 专业技能、工作经历、项目成果、学习能力 |
| 中级[3-5年] | 3-5年 | 2页 | 项目领导、技术深度、业务理解、独立负责 |
| 高级[5-10年] | 5-10年 | 2-3页 | 架构设计、技术规划、团队管理、业务决策 |
| 资深[10年以上] | 10年+ | 2-3页 | 战略规划、行业影响力、高管决策、创新推动 |

### 选择流程
1. 识别用户的**目标岗位**和**行业** → 从 63 套模板（深度档优先、骨架档兜底）中匹配最接近的模板
2. 识别用户的**工作年限** → 确定经验级别和叙事重心
3. 识别用户的**目标公司类型** → 选择4种风格之一
4. 应用模板的**板块结构**、**关键词库**、**量化指标**、**改写语调**

## 注意事项

### 模板使用
- **每次运行必须选择模板**：不能跳过模板选择步骤
- **模板优先级**：Sample 规则 > Playbook 规则 > 默认规则
- **模板感知输出**：在对话区报告中**不**说明使用的模板

### 输出格式
- **对话区报告**：使用 Markdown 格式，结构清晰，层次分明
- **文件输出**：仅包含优化后的简历内容，不包含任何诊断信息
- **文件命名**：`简历_优化版_YYYYMMDD_HHMMSS.md`

### 评分客观性
- 基于客观数据和明确标准评分，提供评分依据

### 问题质量
- 每个问题必须给出明确的影响和可执行的修复建议，不得编造
