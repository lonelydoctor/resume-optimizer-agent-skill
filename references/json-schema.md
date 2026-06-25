# JSON Schema 定义

## 概览
本文档定义了简历优化 Skill 的输出 JSON Schema，版本为 `resume_skill_v1`。所有输出必须严格遵守此 Schema，字段名一字不差。

## 目录
- [完整 Schema](#完整-schema)
- [字段详细说明](#字段详细说明)
- [示例输出](#示例输出)

## 完整 Schema

```json
{
  "schema_version": "resume_skill_v1",
  "resume_outputs": {
    "resume_docx_url": "",
    "resume_pdf_url": "",
    "resume_markdown": "",
    "version_id": "",
    "version_label": "",
    "diff_summary": ""
  },
  "diagnosis": {
    "overall_score": 0,
    "score_level": "A|B|C|D",
    "dimension_scores": [
      {
        "key": "job_fit",
        "name": "专业吻合度",
        "score": 0,
        "desc": "",
        "fix_tips": []
      },
      {
        "key": "completeness",
        "name": "内容完整度",
        "score": 0,
        "desc": "",
        "fix_tips": []
      },
      {
        "key": "readability",
        "name": "阅读效率",
        "score": 0,
        "desc": "",
        "fix_tips": []
      },
      {
        "key": "achievement",
        "name": "业绩证明度",
        "score": 0,
        "desc": "",
        "fix_tips": []
      },
      {
        "key": "stability",
        "name": "稳定性",
        "score": 0,
        "desc": "",
        "fix_tips": []
      },
      {
        "key": "endorsement",
        "name": "背书与潜力",
        "score": 0,
        "desc": "",
        "fix_tips": []
      }
    ],
    "ats_and_keywords": {
      "ats_risk_level": "low|medium|high",
      "keyword_coverage_pct": 0,
      "covered_keywords": [],
      "missing_keywords": [],
      "keyword_density_notes": []
    },
    "issues": [
      {
        "severity": "P0|P1|P2",
        "category": "结构|表述|量化|关键词|格式|真实性风险|中英一致性",
        "title": "",
        "why_it_matters": "",
        "how_to_fix": "",
        "example_before": "",
        "example_after": ""
      }
    ],
    "strengths": [
      {
        "title": "",
        "evidence": ""
      }
    ],
    "quick_wins": [
      {
        "title": "",
        "steps": []
      }
    ]
  },
  "renderers": {
    "diagnosis_report_html": "",
    "diagnosis_report_md": ""
  },
  "next_actions": [
    {
      "title": "",
      "priority": "P0|P1|P2",
      "eta_minutes": 0
    }
  ]
}
```

## 字段详细说明

### 根字段

#### schema_version
- **类型**：string
- **必需**：是
- **固定值**：`"resume_skill_v1"`
- **说明**：Schema 版本标识

### resume_outputs（简历输出）

#### resume_docx_url
- **类型**：string
- **必需**：是
- **说明**：DOCX 文件 URL（若系统支持文件导出则填充，否则留空字符串）

#### resume_pdf_url
- **类型**：string
- **必需**：是
- **说明**：PDF 文件 URL（同上）

#### resume_markdown
- **类型**：string
- **必需**：是
- **说明**：优化后的简历 Markdown 格式（可直接复制到 Word）

#### version_id
- **类型**：string
- **必需**：是
- **说明**：本次版本 ID（可使用时间戳或 UUID）
- **示例**：`"20240115-001"` 或 `"550e8400-e29b-41d4-a716-446655440000"`

#### version_label
- **类型**：string
- **必需**：是
- **说明**：用户提供的版本标签或自动生成的标签
- **示例**：`"投递字节-优化版"` 或 `"数据分析师-v1"`

#### diff_summary
- **类型**：string
- **必需**：是
- **说明**：用 3-7 条要点总结"相比原简历改了什么"
- **示例**：
  ```text
  1. 新增个人简介，突出 5 年数据分析经验
  2. 工作经历 bullets 全部改写为量化表达
  3. 新增项目经历：用户增长分析项目
  4. 技能部分重新分类，突出 SQL 和 Python
  5. 调整简历结构，将教育经历移至最后
  ```

### diagnosis（诊断）

#### overall_score
- **类型**：number
- **必需**：是
- **范围**：0-100
- **说明**：总分

#### score_level
- **类型**：string
- **必需**：是
- **枚举值**：`"A"`、`"B"`、`"C"`、`"D"`
- **说明**：等级标识
  - A = 85-100（可直接投递）
  - B = 70-84（小修即可投递）
  - C = 55-69（建议重点改）
  - D < 55（不建议投递）

#### dimension_scores（六维度评分）

##### key
- **类型**：string
- **必需**：是
- **枚举值**：`"job_fit"`、`"completeness"`、`"readability"`、`"achievement"`、`"stability"`、`"endorsement"`
- **说明**：维度 key（必须使用固定值）

##### name
- **类型**：string
- **必需**：是
- **说明**：维度名称（中文）
- **示例**：`"专业吻合度"`、`"内容完整度"` 等

##### score
- **类型**：number
- **必需**：是
- **范围**：0-100
- **说明**：该维度得分

##### desc
- **类型**：string
- **必需**：是
- **说明**：评分依据（一句话解释为什么给这个分数）
- **示例**：
  ```text
  专业吻合度高，技能覆盖目标岗位要求，项目经历高度相关，但缺少部分业务关键词
  ```

##### fix_tips
- **类型**：array of string
- **必需**：是
- **说明**：修复建议（至少 2 条）
- **示例**：
  ```json
  [
    "在技能部分添加 JD 中要求的 Spark 和机器学习技能",
    "在项目经历中突出数据分析和建模经验",
    "优化个人简介，强化与目标岗位的匹配度"
  ]
  ```

#### ats_and_keywords（ATS & 关键词）

##### ats_risk_level
- **类型**：string
- **必需**：是
- **枚举值**：`"low"`、`"medium"`、`"high"`
- **说明**：ATS 风险等级
  - low：关键词覆盖率高，ATS 解析友好
  - medium：关键词覆盖率一般，存在一定风险
  - high：关键词覆盖率低，ATS 解析风险高

##### keyword_coverage_pct
- **类型**：number
- **必需**：是
- **范围**：0-100
- **说明**：关键词覆盖率百分比

##### covered_keywords
- **类型**：array of string
- **必需**：是
- **说明**：已覆盖的关键词列表
- **示例**：`["Python", "SQL", "数据分析", "A/B 测试", "数据可视化"]`

##### missing_keywords
- **类型**：array of string
- **必需**：是
- **说明**：缺失的关键词列表
- **示例**：`["Spark", "机器学习", "大数据平台", "实时数仓"]`

##### keyword_density_notes
- **类型**：array of string
- **必需**：是
- **说明**：关键词密度分析笔记
- **示例**：
  ```json
  [
    "Python 关键词在简历中出现 8 次，密度适中",
    "SQL 关键词在简历中出现 5 次，密度适中",
    "数据分析关键词在简历中出现 3 次，建议适当增加"
  ]
  ```

#### issues（问题清单）

##### severity
- **类型**：string
- **必需**：是
- **枚举值**：`"P0"`、`"P1"`、`"P2"`
- **说明**：严重程度
  - P0：严重问题，必须立即修复（如：缺失联系方式、简历格式错误）
  - P1：重要问题，建议优先修复（如：缺乏量化、关键词缺失）
  - P2：一般问题，可以逐步优化（如：排版不够美观、表达可以更精炼）

##### category
- **类型**：string
- **必需**：是
- **枚举值**：`"结构"`、`"表述"`、`"量化"`、`"关键词"`、`"格式"`、`"真实性风险"`、`"中英一致性"`
- **说明**：问题类别

##### title
- **类型**：string
- **必需**：是
- **说明**：问题标题（简洁明了）
- **示例**：`"工作经历缺乏量化指标"`、`"技能部分与目标岗位不匹配"`

##### why_it_matters
- **类型**：string
- **必需**：是
- **说明**：为什么这个问题重要（一句话解释影响）
- **示例**：
  ```text
  HR 和面试官无法从"负责产品迭代"中看到你的实际贡献，难以判断你的能力和价值
  ```

##### how_to_fix
- **类型**：string
- **必需**：是
- **说明**：如何修复（具体的、可执行的建议）
- **示例**：
  ```text
  将"负责产品迭代"改为"主导 8 个产品迭代，通过数据驱动优化，使用户满意度提升 25%"
  ```

##### example_before
- **类型**：string
- **必需**：是
- **说明**：修改前示例（不得编造事实，只改写表达）
- **示例**：`"负责产品设计和需求分析"`

##### example_after
- **类型**：string
- **必需**：是
- **说明**：修改后示例（基于事实的优化改写）
- **示例**：`"主导 5 个产品迭代，通过数据驱动优化，使用户满意度提升 25%"`

#### strengths（优势亮点）

##### title
- **类型**：string
- **必需**：是
- **说明**：优势标题
- **示例**：`"5 年数据分析经验，擅长用户增长"`

##### evidence
- **类型**：string
- **必需**：是
- **说明**：证据（具体的事实或数据）
- **示例**：
  ```text
  在 3 年的电商数据分析经历中，主导过 5 个用户增长项目，使日活用户从 100 万增长至 500 万
  ```

#### quick_wins（快速优化建议）

##### title
- **类型**：string
- **必需**：是
- **说明**：Quick Win 标题
- **示例**：`"优化个人简介，突出核心竞争力"`

##### steps
- **类型**：array of string
- **必需**：是
- **说明**：具体步骤（每条步骤都是可执行的）
- **示例**：
  ```json
  [
    "统计工作年限和核心技能",
    "列出 2-3 个最突出的项目成果",
    "用一句话总结：X 年 + Y 经验 + Z 成果",
    "确保控制在 3 句话以内"
  ]
  ```

### renderers（渲染器）

#### diagnosis_report_html
- **类型**：string
- **必需**：是
- **说明**：HTML 格式的诊断报告（内联 CSS，不依赖外链）
- **要求**：
  - 必须是完整的 HTML 文档（包含 `<html>`、`<head>`、`<body>`）
  - 所有样式使用内联 CSS（`style` 属性）
  - 不依赖外链脚本或样式
  - 所有数据必须来自 JSON（不要写死数据）

#### diagnosis_report_md
- **类型**：string
- **必需**：是
- **说明**：Markdown 格式的诊断报告
- **要求**：
  - 使用标准 Markdown 语法
  - 结构清晰，易于阅读
  - 包含所有关键信息

### next_actions（下一步行动）

#### title
- **类型**：string
- **必需**：是
- **说明**：行动标题
- **示例**：`"补充联系方式信息"`、`"优化工作经历量化表达"`

#### priority
- **类型**：string
- **必需**：是
- **枚举值**：`"P0"`、`"P1"`、`"P2"`
- **说明**：优先级

#### eta_minutes
- **类型**：number
- **必需**：是
- **范围**：>= 0
- **说明**：预计完成时间（分钟）
- **示例**：`5`、`15`、`30`

## 示例输出

```json
{
  "schema_version": "resume_skill_v1",
  "resume_outputs": {
    "resume_docx_url": "https://example.com/resume.docx",
    "resume_pdf_url": "https://example.com/resume.pdf",
    "resume_markdown": "# 张三\n\n**数据分析师**\n\n... (简历内容) ...",
    "version_id": "20240115-001",
    "version_label": "投递字节-优化版",
    "diff_summary": "1. 新增个人简介，突出 5 年数据分析经验\n2. 工作经历 bullets 全部改写为量化表达\n3. 新增项目经历：用户增长分析项目\n4. 技能部分重新分类，突出 SQL 和 Python\n5. 调整简历结构，将教育经历移至最后"
  },
  "diagnosis": {
    "overall_score": 78,
    "score_level": "B",
    "dimension_scores": [
      {
        "key": "job_fit",
        "name": "专业吻合度",
        "score": 85,
        "desc": "技能覆盖目标岗位要求，项目经历高度相关，但缺少 Spark 和机器学习技能",
        "fix_tips": [
          "在技能部分添加 Spark 和机器学习技能",
          "在项目经历中突出数据分析和建模经验",
          "优化个人简介，强化与目标岗位的匹配度"
        ]
      },
      {
        "key": "completeness",
        "name": "内容完整度",
        "score": 90,
        "desc": "模块齐全，信息详尽，无缺失",
        "fix_tips": [
          "补充具体的项目时间",
          "添加教育经历的具体起止时间"
        ]
      },
      {
        "key": "readability",
        "name": "阅读效率",
        "score": 75,
        "desc": "结构基本清晰，但部分段落过长，信息分散",
        "fix_tips": [
          "精简个人简介，控制在 3 句话以内",
          "优化工作经历的排版，使用 bullet 列表",
          "调整段落长度，每段不超过 3 句话"
        ]
      },
      {
        "key": "achievement",
        "name": "业绩证明度",
        "score": 70,
        "desc": "部分有量化，但整体影响力描述不足",
        "fix_tips": [
          "为每个 bullet 添加量化指标（数字、百分比）",
          "明确每个项目的影响范围和成果",
          "补充可验证的证据（如数据、用户反馈）"
        ]
      },
      {
        "key": "stability",
        "name": "稳定性",
        "score": 85,
        "desc": "任职稳定，跳槽有合理说明",
        "fix_tips": [
          "补充每段工作的离职原因说明",
          "优化职业发展叙事，体现成长路径"
        ]
      },
      {
        "key": "endorsement",
        "name": "背书与潜力",
        "score": 72,
        "desc": "有一定项目经历，但知名项目背书不足",
        "fix_tips": [
          "突出与知名客户或知名项目的合作经历",
          "补充具体的协作对象和团队规模",
          "强化可迁移能力的呈现"
        ]
      }
    ],
    "ats_and_keywords": {
      "ats_risk_level": "medium",
      "keyword_coverage_pct": 75,
      "covered_keywords": [
        "Python",
        "SQL",
        "数据分析",
        "A/B 测试",
        "数据可视化"
      ],
      "missing_keywords": [
        "Spark",
        "机器学习",
        "大数据平台",
        "实时数仓"
      ],
      "keyword_density_notes": [
        "Python 关键词在简历中出现 8 次，密度适中",
        "SQL 关键词在简历中出现 5 次，密度适中",
        "数据分析关键词在简历中出现 3 次，建议适当增加"
      ]
    },
    "issues": [
      {
        "severity": "P0",
        "category": "量化",
        "title": "工作经历缺乏量化指标",
        "why_it_matters": "HR 和面试官无法从'负责产品迭代'中看到你的实际贡献，难以判断你的能力和价值",
        "how_to_fix": "将'负责产品迭代'改为'主导 8 个产品迭代，通过数据驱动优化，使用户满意度提升 25%'",
        "example_before": "负责产品设计和需求分析",
        "example_after": "主导 5 个产品迭代，通过数据驱动优化，使用户满意度提升 25%"
      },
      {
        "severity": "P1",
        "category": "关键词",
        "title": "技能部分与目标岗位不匹配",
        "why_it_matters": "JD 明确要求 Spark 和机器学习技能，但简历中未体现，可能被 ATS 系统过滤",
        "how_to_fix": "在技能部分添加 Spark 和机器学习技能，并在项目经历中体现相关经验",
        "example_before": "技能：Python、SQL、数据分析",
        "example_after": "技能：Python、SQL、Spark、机器学习、数据分析"
      },
      {
        "severity": "P2",
        "category": "表述",
        "title": "个人简介过长，不够精炼",
        "why_it_matters": "HR 阅读每份简历的时间只有 6-10 秒，过长的简介会浪费关键信息展示空间",
        "how_to_fix": "精简为 3 句话，突出核心竞争力：X 年 + Y 经验 + Z 成果",
        "example_before": "我是一名数据分析师，有 5 年的数据分析经验，擅长使用 Python、SQL 进行数据分析和可视化，参与过多个用户增长项目，对电商业务有深入理解，有良好的沟通能力和团队协作能力，希望能在贵公司继续发挥我的专业优势...",
        "example_after": "5 年数据分析经验，擅长用户增长，主导过 5 个用户增长项目，使日活用户从 100 万增长至 500 万"
      }
    ],
    "strengths": [
      {
        "title": "5 年数据分析经验，擅长用户增长",
        "evidence": "在 3 年的电商数据分析经历中，主导过 5 个用户增长项目，使日活用户从 100 万增长至 500 万"
      },
      {
        "title": "技术栈全面，Python 和 SQL 熟练",
        "evidence": "Python 和 SQL 在简历中多次出现，表明技术能力扎实，能够独立完成数据提取、分析和可视化"
      },
      {
        "title": "项目成果明确，有数据支撑",
        "evidence": "多个项目都有明确的量化指标（用户增长 500%、转化率提升 20%），成果可验证"
      }
    ],
    "quick_wins": [
      {
        "title": "优化个人简介，突出核心竞争力",
        "steps": [
          "统计工作年限和核心技能",
          "列出 2-3 个最突出的项目成果",
          "用一句话总结：X 年 + Y 经验 + Z 成果",
          "确保控制在 3 句话以内"
        ]
      },
      {
        "title": "量化工作经历 bullets",
        "steps": [
          "梳理每段工作的主要成果",
          "为每个 bullet 添加量化指标（数字、百分比）",
          "使用'动词 + 任务 + 方法 + 结果'的结构",
          "确保每个 bullet 都能体现你的贡献"
        ]
      },
      {
        "title": "补充缺失的关键词",
        "steps": [
          "从 JD 中提取硬技能关键词",
          "在技能部分添加缺失的关键词",
          "在项目经历中自然地体现这些技能",
          "确保关键词密度适中（每个关键词出现 3-5 次）"
        ]
      }
    ]
  },
  "renderers": {
    "diagnosis_report_html": "<!DOCTYPE html>... (HTML 内容) ...</html>",
    "diagnosis_report_md": "# 简历诊断报告\n\n... (Markdown 内容) ..."
  },
  "next_actions": [
    {
      "title": "补充联系方式信息",
      "priority": "P0",
      "eta_minutes": 5
    },
    {
      "title": "优化工作经历量化表达",
      "priority": "P1",
      "eta_minutes": 30
    },
    {
      "title": "补充 Spark 和机器学习技能",
      "priority": "P1",
      "eta_minutes": 10
    },
    {
      "title": "优化个人简介",
      "priority": "P2",
      "eta_minutes": 15
    },
    {
      "title": "精简简历排版",
      "priority": "P2",
      "eta_minutes": 20
    }
  ]
}
```

## 注意事项

### Schema 严格遵守
- 字段名必须与 Schema 一字不差
- 数据类型必须正确
- 必需字段不能为空（可以用空字符串或空数组）

### JSON 输出格式
- **唯一输出**：仅输出 JSON 对象，不要输出任何解释性文本
- 使用标准的 JSON 格式（双引号，逗号分隔）
- 确保所有字符串都正确转义

### 数据质量
- 所有数据必须基于用户输入，不得编造
- 示例（example_before、example_after）必须基于真实内容，只改写表达
- 评分必须客观，基于明确标准
