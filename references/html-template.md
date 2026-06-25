# HTML 模板参考

## 概览
本文档提供完整的 HTML 模板代码，用于生成美观、可视化的简历诊断报告。

**重要提示**：本模板与 `scripts/generate_visual_report.py` 脚本生成的 HTML 报告完全一致。如果需要修改报告样式，请同步修改脚本中的 HTML 生成逻辑。

## 目录
- [完整 HTML 模板](#完整-html-模板)
- [CSS 样式说明](#css-样式说明)
- [SVG 雷达图](#svg-雷达图)
- [数据填充说明](#数据填充说明)

## 完整 HTML 模板

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>简历诊断报告</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
            background: #f5f5f5; 
            padding: 20px; 
            line-height: 1.6;
            color: #333;
        }
        .container { 
            max-width: 900px; 
            margin: 0 auto; 
            background: white; 
            border-radius: 8px; 
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        .header { 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            color: white; 
            padding: 40px 30px; 
            text-align: center;
        }
        .header h1 { font-size: 32px; margin-bottom: 15px; }
        .score-display { font-size: 48px; font-weight: bold; margin: 20px 0; }
        .score-level { 
            display: inline-block; 
            padding: 8px 20px; 
            border-radius: 20px; 
            font-size: 14px;
            background: #2196f3;
            color: white;
        }
        .content { padding: 30px; }
        .section { margin-bottom: 30px; }
        .section h2 { 
            color: #667eea; 
            border-bottom: 2px solid #667eea; 
            padding-bottom: 10px; 
            margin-bottom: 20px;
            font-size: 20px;
        }
        .radar-chart { text-align: center; margin: 20px 0; }
        .radar-chart svg { max-width: 350px; }
        
        .dimension-table { width: 100%; border-collapse: collapse; }
        .dimension-table td { padding: 12px; border-bottom: 1px solid #eee; }
        .dimension-table td:first-child { width: 120px; font-weight: 500; }
        .dimension-table td:last-child { width: 80px; text-align: right; }
        .score-bar { width: 200px; height: 8px; background: #e0e0e0; border-radius: 4px; overflow: hidden; }
        .score-fill { height: 100%; border-radius: 4px; }
        
        .issue-section { margin-bottom: 20px; padding: 15px; background: #f9f9f9; border-radius: 6px; }
        .issue-section h4 { margin-bottom: 15px; font-size: 16px; }
        .issue-item { 
            background: white; 
            padding: 12px; 
            margin-bottom: 10px; 
            border-radius: 4px;
            border-left: 3px solid #f44336;
        }
        .issue-title { font-weight: 600; margin-bottom: 5px; }
        .issue-why { color: #666; font-size: 14px; margin-bottom: 5px; }
        .issue-fix { color: #2196f3; font-size: 14px; margin-top: 8px; }
        .issue-example { 
            background: #f0f7ff; 
            padding: 8px; 
            margin-top: 8px; 
            border-radius: 3px;
            font-size: 13px;
            color: #666;
        }
        
        .strength-item { 
            display: flex; 
            align-items: flex-start; 
            padding: 12px; 
            margin-bottom: 10px;
            background: #f0f9f0;
            border-radius: 6px;
        }
        .strength-icon { 
            color: #4caf50; 
            font-size: 20px; 
            margin-right: 10px;
            font-weight: bold;
        }
        .strength-title { font-weight: 600; color: #2e7d32; }
        .strength-evidence { color: #666; font-size: 14px; margin-top: 3px; }
        
        .quick-win-item { 
            padding: 15px; 
            margin-bottom: 12px;
            background: #fff8e1;
            border-radius: 6px;
            border-left: 3px solid #ffc107;
        }
        .quick-win-title { font-weight: 600; margin-bottom: 8px; color: #f57c00; }
        .quick-win-item ol { margin-left: 20px; margin-top: 8px; }
        .quick-win-item li { margin-bottom: 5px; color: #666; }
        
        .ats-section { 
            padding: 20px; 
            background: #f5f5f5; 
            border-radius: 6px;
            margin-top: 15px;
        }
        .ats-risk { 
            display: inline-block; 
            padding: 5px 15px; 
            border-radius: 4px; 
            color: white;
            font-weight: 600;
            background: #ff9800;
        }
        .keyword-coverage { 
            font-size: 24px; 
            font-weight: bold; 
            color: #667eea;
            margin: 10px 0;
        }
        .missing-keywords { 
            margin-top: 10px; 
            padding: 10px; 
            background: #ffebee;
            border-radius: 4px;
            color: #c62828;
        }
        
        .footer { 
            text-align: center; 
            padding: 20px; 
            color: #999; 
            font-size: 12px;
            border-top: 1px solid #eee;
        }
        
        .stats-grid { 
            display: grid; 
            grid-template-columns: repeat(3, 1fr); 
            gap: 15px; 
            margin: 20px 0;
        }
        .stat-card { 
            text-align: center; 
            padding: 15px; 
            background: #f9f9f9; 
            border-radius: 6px;
        }
        .stat-number { font-size: 28px; font-weight: bold; }
        .stat-label { color: #666; font-size: 14px; margin-top: 5px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 简历诊断报告</h1>
            <div style="font-size: 14px; opacity: 0.9; margin-bottom: 10px;">总体评分</div>
            <div class="score-display">{overall_score}<span style="font-size:24px">/100</span></div>
            <span class="score-level">等级 {score_level}</span>
        </div>
        
        <div class="content">
            <!-- 统计概览 -->
            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-number" style="color: #f44336">{p0_count}</div>
                    <div class="stat-label">严重问题</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number" style="color: #ff9800">{p1_count}</div>
                    <div class="stat-label">建议修复</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number" style="color: #2196f3">{p2_count}</div>
                    <div class="stat-label">可选优化</div>
                </div>
            </div>
            
            <!-- 六维度评分 -->
            <div class="section">
                <h2>六维度评分</h2>
                <div class="radar-chart">
                    {radar_svg}
                </div>
                <table class="dimension-table">
                    {dimension_table_rows}
                </table>
            </div>
            
            <!-- ATS 关键词分析 -->
            <div class="section">
                <h2>ATS 关键词分析</h2>
                <div class="ats-section">
                    <div>ATS 识别风险：<span class="ats-risk">{ats_risk_text}</span></div>
                    <div class="keyword-coverage">关键词覆盖率：{keyword_coverage}%</div>
                    {missing_keywords_html}
                </div>
            </div>
            
            <!-- 问题清单 -->
            <div class="section">
                <h2>问题清单</h2>
                {issues_html}
            </div>
            
            <!-- 优势亮点 -->
            <div class="section">
                <h2>优势亮点</h2>
                {strengths_html}
            </div>
            
            <!-- 快速改进建议 -->
            <div class="section">
                <h2>快速改进建议</h2>
                {quick_wins_html}
            </div>
        </div>
        
        <div class="footer">
            由「求职匹配度分析&简历定制」技能生成 | 报告仅供参考，建议结合自身情况调整
        </div>
    </div>
</body>
</html>
```

## CSS 样式说明

### 页面布局
- `.container`: 主容器，最大宽度 900px，居中显示，带阴影和圆角
- `.header`: 头部渐变背景，展示总体评分
- `.content`: 主要内容区域，内边距 30px
- `.section`: 每个部分的容器，底部外边距 30px

### 评分显示
- `.score-display`: 总分显示，大字体（48px）
- `.score-level`: 等级标签，圆角样式，不同等级不同颜色
  - A: `#4caf50`（绿色）
  - B: `#2196f3`（蓝色）
  - C: `#ff9800`（橙色）
  - D: `#f44336`（红色）

### 统计卡片
- `.stats-grid`: 三列网格布局
- `.stat-card`: 单个统计卡片
- `.stat-number`: 统计数字，大字体
- `.stat-label`: 统计标签

## SVG 雷达图

雷达图使用 SVG 绘制，展示六个维度的得分：

```xml
<svg viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg">
    <!-- 背景网格（5层，每20分一层） -->
    <polygon points="..." fill="none" stroke="#e0e0e0" stroke-width="1"/>
    
    <!-- 轴线（从中心到每个维度） -->
    <line x1="150" y1="150" x2="..." stroke="#e0e0e0" stroke-width="1"/>
    
    <!-- 数据多边形（半透明填充） -->
    <polygon points="..." fill="rgba(102, 126, 234, 0.3)" stroke="#667eea" stroke-width="2"/>
    
    <!-- 数据点 -->
    <circle cx="..." cy="..." r="4" fill="#667eea"/>
    
    <!-- 维度标签（带分数） -->
    <text x="..." y="..." text-anchor="middle" font-size="11" fill="#666">维度名称 (分数)</text>
</svg>
```

### 六维度定义
1. **专业吻合度** (job_fit)
2. **内容完整度** (completeness)
3. **阅读效率** (readability)
4. **业绩证明度** (achievement)
5. **稳定性** (stability)
6. **背书与潜力** (endorsement)

### 坐标计算
- 中心点: (150, 150)
- 半径: 100
- 角度分布: 每个维度间隔 60 度
- 起始角度: -90 度（顶部）

## 数据填充说明

### 必需变量

| 变量名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| `{overall_score}` | number | 总体评分 (0-100) | 78 |
| `{score_level}` | string | 等级 (A/B/C/D) | B |
| `{p0_count}` | number | P0 问题数量 | 3 |
| `{p1_count}` | number | P1 问题数量 | 2 |
| `{p2_count}` | number | P2 问题数量 | 1 |
| `{radar_svg}` | string | 雷达图 SVG 代码 | 见上节 |
| `{dimension_table_rows}` | string | 维度表格行 | 见下节 |
| `{ats_risk_text}` | string | ATS 风险文本 | "中风险" |
| `{keyword_coverage}` | number | 关键词覆盖率 | 65 |
| `{missing_keywords_html}` | string | 缺失关键词 HTML | 见下节 |
| `{issues_html}` | string | 问题列表 HTML | 见下节 |
| `{strengths_html}` | string | 优势列表 HTML | 见下节 |
| `{quick_wins_html}` | string | 快速改进建议 HTML | 见下节 |

### 维度表格行

```html
<tr>
    <td>{dimension_name}</td>
    <td>
        <div class="score-bar">
            <div class="score-fill" style="width: {score_bar_width}px; background: {bar_color}"></div>
        </div>
    </td>
    <td class="score-value">{score}/100</td>
</tr>
```

- `{dimension_name}`: 维度名称
- `{score_bar_width}`: 进度条宽度（score * 2）
- `{bar_color}`: 进度条颜色（≥80: `#4caf50`, ≥60: `#ff9800`, <60: `#f44336`）
- `{score}`: 维度分数

### 缺失关键词 HTML

```html
<div class="missing-keywords">
    <strong>缺失关键词：</strong>{keyword_list}
</div>
```

- `{keyword_list}`: 关键词列表，逗号分隔

### 问题列表 HTML

```html
<div class="issue-section">
    <h4 style="color: {color}">{label} ({count}条)</h4>
    <div class="issue-item">
        <div class="issue-title">{index}. {title}</div>
        <div class="issue-why">影响：{why_it_matters}</div>
        <div class="issue-fix">修复建议：{how_to_fix}</div>
        <div class="issue-example">示例：{example_after}</div>
    </div>
</div>
```

- `{color}`: P0: `#f44336`, P1: `#ff9800`, P2: `#2196f3`
- `{label}`: "必须立即修复" / "建议修复" / "可选优化"
- `{count}`: 该优先级问题数量

### 优势列表 HTML

```html
<div class="strength-item">
    <span class="strength-icon">✓</span>
    <div>
        <div class="strength-title">{title}</div>
        <div class="strength-evidence">{evidence}</div>
    </div>
</div>
```

### 快速改进建议 HTML

```html
<div class="quick-win-item">
    <div class="quick-win-title">{title}</div>
    <ol>
        <li>{step_1}</li>
        <li>{step_2}</li>
        <li>{step_3}</li>
    </ol>
</div>
```

## 数据来源

所有数据来自诊断 JSON，结构如下：

```json
{
  "diagnosis": {
    "overall_score": 78,
    "score_level": "B",
    "dimension_scores": [
      {
        "key": "job_fit",
        "name": "专业吻合度",
        "score": 80,
        "desc": "...",
        "fix_tips": ["..."]
      },
      ...
    ],
    "ats_and_keywords": {
      "ats_risk_level": "medium",
      "keyword_coverage_pct": 65,
      "covered_keywords": ["Java", "Spring"],
      "missing_keywords": ["Redis", "微服务"]
    },
    "issues": [
      {
        "severity": "P0",
        "category": "量化",
        "title": "工作成果缺少数据支撑",
        "why_it_matters": "...",
        "how_to_fix": "...",
        "example_before": "...",
        "example_after": "..."
      },
      ...
    ],
    "strengths": [
      {
        "title": "技术栈匹配度高",
        "evidence": "..."
      },
      ...
    ],
    "quick_wins": [
      {
        "title": "补充量化数据",
        "steps": ["统计...", "记录...", "补充..."]
      },
      ...
    ]
  }
}
```

## 注意事项

1. **数据一致性**：确保 HTML 报告中显示的所有数据与输入的诊断数据完全一致
2. **编码问题**：确保 HTML 文件使用 UTF-8 编码
3. **响应式设计**：报告已适配移动端和桌面端
4. **SVG 兼容性**：雷达图使用标准 SVG，支持所有现代浏览器
5. **样式内联**：所有 CSS 样式内联在 `<head>` 中，无需外部样式表
