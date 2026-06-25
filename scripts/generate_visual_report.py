#!/usr/bin/env python3
"""
简历诊断可视化报告生成脚本
生成包含雷达图的 HTML 报告

使用方法:
    python generate_visual_report.py <diagnosis_json_path> <output_html_path> [--skill-root <dir>]

示例:
    python generate_visual_report.py diagnosis_result.json report.html

说明:
    --skill-root 可选，用于覆盖技能根目录（脚本据此定位同级的 references/ 与 assets/）。
    不传时自动按本脚本 __file__ 推导（scripts/ 的上级目录），保持向后兼容。
"""

import sys
import json
import os
import math
from pathlib import Path


# 当前渲染语言（"zh" 默认中文 / "en" 英文）。由 generate_html_report 在运行时设置。
LANG = "zh"

# 全部 UI 文案，按短稳定 key 索引。zh 为既有文案，en 为英文适配版（面向美国技术岗）。
LABELS = {
    "zh": {
        # 维度名（雷达图）
        "dim_job_fit": "专业吻合度",
        "dim_completeness": "内容完整度",
        "dim_readability": "阅读效率",
        "dim_achievement": "业绩证明度",
        "dim_stability": "稳定性",
        "dim_endorsement": "背书与潜力",
        # 页面标题 / 主标题
        "report_title": "简历诊断报告",
        "overall_score": "总体评分",
        "grade": "等级 {score_level}",
        # 统计卡片
        "stat_p0": "严重问题",
        "stat_p1": "建议修复",
        "stat_p2": "可选优化",
        # 区块标题
        "section_dimensions": "六维度评分",
        "section_action_plan": "本次最该先改的几件事",
        "section_hiring_gates": "招聘门槛解释",
        "section_evidence_matrix": "证据矩阵",
        "section_ats": "ATS 关键词分析",
        "section_issues": "问题清单",
        "section_strengths": "优势亮点",
        "section_quick_wins": "快速改进建议",
        # ATS 区块
        "ats_risk_prefix": "ATS 识别风险：",
        "ats_coverage_prefix": "关键词覆盖率：",
        "ats_missing_prefix": "缺失关键词：",
        "ats_missing_more": " 等{N}个",
        # 风险文案
        "risk_low": "低风险",
        "risk_medium": "中风险",
        "risk_high": "高风险",
        # 严重等级标签
        "severity_p0": "必须立即修复",
        "severity_p1": "建议修复",
        "severity_p2": "可选优化",
        # 问题内联
        "issue_impact": "影响：",
        "issue_fix": "修复建议：",
        "issue_example": "示例：",
        "issue_count": "({N}条)",
        # 行动清单内联
        "action_item_fallback": "待处理事项",
        "action_impact": "影响：",
        "action_fix": "修复：",
        "action_needs": "需要补充：",
        "action_gain": "预计提分：+{g}",
        # 兜底标题
        "strength_fallback": "优势亮点",
        "quick_win_fallback": "改进建议",
        # 空状态
        "empty_issues": "未发现明显问题",
        "empty_strengths": "暂未识别出明显优势",
        "empty_quick_wins": "暂无快速改进建议",
        "empty_action_plan": "暂无行动清单",
        "empty_hiring_gates": "暂无招聘门槛评估",
        "empty_evidence_matrix": "暂无证据矩阵",
        "gate_label": "影响环节：",
        "gate_evaluator": "评估者：",
        "gate_evidence": "证据：",
        "gate_gaps": "缺口：",
        "gate_next": "下一步：",
        "evidence_requirement": "岗位要求",
        "evidence_gate": "招聘环节",
        "evidence_status": "证据状态",
        "evidence_resume": "简历证据",
        "evidence_interview": "面试故事",
        "evidence_question": "补充问题",
        # 页脚
        "footer": "由「求职匹配度分析&简历定制」技能生成 | 报告仅供参考，建议结合自身情况调整",
    },
    "en": {
        # Dimension names (radar chart)
        "dim_job_fit": "Job Fit",
        "dim_completeness": "Completeness",
        "dim_readability": "Readability",
        "dim_achievement": "Impact & Achievements",
        "dim_stability": "Stability",
        "dim_endorsement": "Endorsement & Potential",
        # Page title / H1
        "report_title": "Resume Diagnostic Report",
        "overall_score": "Overall Score",
        "grade": "Grade {score_level}",
        # Stat cards
        "stat_p0": "Critical (P0)",
        "stat_p1": "Recommended (P1)",
        "stat_p2": "Optional (P2)",
        # Section headers
        "section_dimensions": "Six-Dimension Scores",
        "section_action_plan": "Top Fixes to Make First",
        "section_hiring_gates": "Hiring Gate Explanation",
        "section_evidence_matrix": "Evidence Matrix",
        "section_ats": "ATS & Keyword Analysis",
        "section_issues": "Issues",
        "section_strengths": "Strengths",
        "section_quick_wins": "Quick Wins",
        # ATS block
        "ats_risk_prefix": "ATS parsing risk: ",
        "ats_coverage_prefix": "Keyword coverage: ",
        "ats_missing_prefix": "Missing keywords: ",
        "ats_missing_more": " and {N} more",
        # Risk text
        "risk_low": "Low risk",
        "risk_medium": "Medium risk",
        "risk_high": "High risk",
        # Severity labels
        "severity_p0": "Must fix now",
        "severity_p1": "Recommended",
        "severity_p2": "Optional",
        # Issue inline
        "issue_impact": "Impact: ",
        "issue_fix": "Fix: ",
        "issue_example": "Example: ",
        "issue_count": "({N})",
        # Action plan inline
        "action_item_fallback": "Action item",
        "action_impact": "Impact: ",
        "action_fix": "Fix: ",
        "action_needs": "Needs: ",
        "action_gain": "Est. gain: +{g}",
        # Fallback titles
        "strength_fallback": "Strength",
        "quick_win_fallback": "Improvement",
        # Empty states
        "empty_issues": "No major issues found",
        "empty_strengths": "No clear strengths identified yet",
        "empty_quick_wins": "No quick wins",
        "empty_action_plan": "No action items",
        "empty_hiring_gates": "No hiring-gate assessment",
        "empty_evidence_matrix": "No evidence matrix",
        "gate_label": "Gate: ",
        "gate_evaluator": "Evaluator: ",
        "gate_evidence": "Evidence: ",
        "gate_gaps": "Gaps: ",
        "gate_next": "Next step: ",
        "evidence_requirement": "Requirement",
        "evidence_gate": "Gate",
        "evidence_status": "Status",
        "evidence_resume": "Resume evidence",
        "evidence_interview": "Interview story",
        "evidence_question": "Follow-up question",
        # Footer
        "footer": "Generated by the Resume Optimizer skill · For reference only; adjust to your situation",
    },
}


def L(key):
    """按当前 LANG 取文案；缺失时回退到中文，再回退到 key 本身。"""
    return LABELS.get(LANG, LABELS["zh"]).get(key, LABELS["zh"].get(key, key))


def resolve_skill_root(skill_root: str = None) -> Path:
    """解析技能根目录。

    优先使用显式传入的 --skill-root；否则按本脚本所在位置推导：
    本脚本位于 <skill_root>/scripts/generate_visual_report.py，故根目录为其父目录的父目录。
    这样无论从哪个工作目录调用脚本，references/ 与 assets/ 都能稳定定位。
    """
    if skill_root:
        return Path(skill_root).expanduser().resolve()
    return Path(__file__).resolve().parent.parent


def generate_radar_chart_svg(dimension_scores: list) -> str:
    """生成六维度雷达图 SVG"""
    
    # 维度配置（6个维度均匀分布）
    dimensions = [
        {"key": "job_fit", "name": L("dim_job_fit")},
        {"key": "completeness", "name": L("dim_completeness")},
        {"key": "readability", "name": L("dim_readability")},
        {"key": "achievement", "name": L("dim_achievement")},
        {"key": "stability", "name": L("dim_stability")},
        {"key": "endorsement", "name": L("dim_endorsement")}
    ]
    
    # 获取分数映射 - 支持key和name两种匹配方式
    score_map = {}
    for d in dimension_scores:
        # 优先使用key字段，如果没有则使用name字段
        key = d.get("key")
        name = d.get("name")
        score = d.get("score", 0)
        if key:
            score_map[key] = score
        if name:
            # 通过name找到对应的key
            for dim in dimensions:
                if dim["name"] == name:
                    score_map[dim["key"]] = score
                    break
    
    # SVG 配置
    size = 300
    center = size // 2
    radius = 100
    
    svg_parts = []
    
    # 背景网格（5层，每20分一层）
    for level in range(1, 6):
        r = radius * level / 5
        points = []
        for i, dim in enumerate(dimensions):
            angle_deg = i * 60  # 每个维度间隔60度
            angle_rad = math.radians(angle_deg - 90)  # 从顶部开始
            x = center + r * math.cos(angle_rad)
            y = center + r * math.sin(angle_rad)
            points.append(f"{x:.1f},{y:.1f}")
        svg_parts.append(f'  <polygon points="{" ".join(points)}" fill="none" stroke="#e0e0e0" stroke-width="1"/>')
    
    # 轴线（从中心到每个维度）
    for i, dim in enumerate(dimensions):
        angle_deg = i * 60
        angle_rad = math.radians(angle_deg - 90)
        x = center + radius * math.cos(angle_rad)
        y = center + radius * math.sin(angle_rad)
        svg_parts.append(f'  <line x1="{center}" y1="{center}" x2="{x:.1f}" y2="{y:.1f}" stroke="#e0e0e0" stroke-width="1"/>')
    
    # 数据多边形
    data_points = []
    for i, dim in enumerate(dimensions):
        score = score_map.get(dim["key"], 0)
        angle_deg = i * 60
        angle_rad = math.radians(angle_deg - 90)
        r = radius * score / 100
        x = center + r * math.cos(angle_rad)
        y = center + r * math.sin(angle_rad)
        data_points.append(f"{x:.1f},{y:.1f}")
    
    svg_parts.append(f'  <polygon points="{" ".join(data_points)}" fill="rgba(102, 126, 234, 0.3)" stroke="#667eea" stroke-width="2"/>')
    
    # 数据点
    for i, dim in enumerate(dimensions):
        score = score_map.get(dim["key"], 0)
        angle_deg = i * 60
        angle_rad = math.radians(angle_deg - 90)
        r = radius * score / 100
        x = center + r * math.cos(angle_rad)
        y = center + r * math.sin(angle_rad)
        svg_parts.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#667eea"/>')
    
    # 标签（在轴线外端）
    label_radius = radius + 30
    for i, dim in enumerate(dimensions):
        angle_deg = i * 60
        angle_rad = math.radians(angle_deg - 90)
        x = center + label_radius * math.cos(angle_rad)
        y = center + label_radius * math.sin(angle_rad)
        score = score_map.get(dim["key"], 0)
        svg_parts.append(f'  <text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="11" fill="#666">{dim["name"]} ({score})</text>')
    
    svg_content = '\n'.join(svg_parts)
    
    return f'''<svg viewBox="0 0 {size} {size}" xmlns="http://www.w3.org/2000/svg">
{svg_content}
</svg>'''


def generate_html_report(diagnosis_data: dict, output_path: str, skill_root: str = None,
                         language: str = None) -> dict:
    """生成完整的 HTML 诊断报告

    参数:
        diagnosis_data: 诊断数据 dict
        output_path:    HTML 输出路径
        skill_root:     可选，技能根目录覆盖。不传时按 __file__ 推导。
                        当前模板内嵌于脚本，暂不读取外部文件；该参数为后续
                        从 references/assets 加载资源预留，且保持调用签名向后兼容。
    """
    # 解析技能根目录（即使当前未直接读取，也确保路径可被稳定定位）
    _ = resolve_skill_root(skill_root)

    # 设定渲染语言（全局 LANG，供 L() 与雷达图使用）；显式 language 优先，否则读数据里的 language 字段
    global LANG
    _lang = language if language is not None else diagnosis_data.get("language", "zh")
    LANG = "en" if str(_lang).lower().startswith("en") else "zh"

    try:
        # 提取数据 - 支持两种数据结构：有diagnosis包装层和没有包装层
        if "diagnosis" in diagnosis_data:
            # 有diagnosis包装层的结构
            diagnosis = diagnosis_data.get("diagnosis", {})
            overall_score = diagnosis.get("overall_score", 0)
            score_level_raw = diagnosis.get("score_level", "C")
            dimension_scores = diagnosis.get("dimension_scores", [])
            ats_data = diagnosis.get("ats_and_keywords", {})
            issues = diagnosis.get("issues", [])
            strengths = diagnosis.get("strengths", [])
            quick_wins = diagnosis.get("quick_wins", [])
            action_plan = diagnosis.get("action_plan", [])
            hiring_gates = diagnosis.get("hiring_gate_assessment", diagnosis.get("hiring_gates", []))
            evidence_matrix = diagnosis.get("evidence_matrix", [])
        else:
            # 没有diagnosis包装层的扁平结构
            overall_score = diagnosis_data.get("overall_score", 0)
            score_level_raw = diagnosis_data.get("score_level", "C")
            dimension_scores = diagnosis_data.get("dimension_scores", [])
            ats_data = diagnosis_data.get("ats_and_keywords", {})
            issues = diagnosis_data.get("issues", [])
            strengths = diagnosis_data.get("strengths", [])
            quick_wins = diagnosis_data.get("quick_wins", [])
            action_plan = diagnosis_data.get("action_plan", [])
            hiring_gates = diagnosis_data.get("hiring_gate_assessment", diagnosis_data.get("hiring_gates", []))
            evidence_matrix = diagnosis_data.get("evidence_matrix", [])
        
        # 标准化score_level（支持中文等级和英文字母）
        level_mapping = {
            "A": "A", "优秀": "A", "高": "A",
            "B": "B", "良好": "B", "中等": "B", "中": "B",
            "C": "C", "及格": "C", "一般": "C", "低": "C",
            "D": "D", "差": "D", "不及格": "D"
        }
        score_level = level_mapping.get(str(score_level_raw).strip(), "C")
        
        # 生成雷达图
        radar_svg = generate_radar_chart_svg(dimension_scores)
        
        # 等级颜色映射
        level_colors = {
            "A": "#4caf50",  # 绿色
            "B": "#2196f3",  # 蓝色
            "C": "#ff9800",  # 橙色
            "D": "#f44336"   # 红色
        }
        level_color = level_colors.get(score_level, "#757575")
        
        # 问题分级统计 - 支持priority和severity两种字段名
        p0_count = sum(1 for i in issues if i.get("severity") == "P0" or i.get("priority") == "P0")
        p1_count = sum(1 for i in issues if i.get("severity") == "P1" or i.get("priority") == "P1")
        p2_count = sum(1 for i in issues if i.get("severity") == "P2" or i.get("priority") == "P2")
        
        # 生成维度得分表格
        dimension_rows = []
        for dim in dimension_scores:
            score = dim.get("score", 0)
            score_bar = int(score / 100 * 200)
            bar_color = "#4caf50" if score >= 80 else "#ff9800" if score >= 60 else "#f44336"
            dimension_rows.append(f'''
            <tr>
                <td>{dim.get("name", dim.get("key", ""))}</td>
                <td>
                    <div class="score-bar">
                        <div class="score-fill" style="width: {score_bar}px; background: {bar_color}"></div>
                    </div>
                </td>
                <td class="score-value">{score}/100</td>
            </tr>
            ''')
        
        dimension_table = '\n'.join(dimension_rows)
        
        # 生成问题列表 - 支持priority和severity两种字段名
        issue_sections = []
        for severity, label, color in [("P0", L("severity_p0"), "#c62828"),
                                       ("P1", L("severity_p1"), "#b26a00"),
                                       ("P2", L("severity_p2"), "#1565c0")]:
            # 支持priority和severity两种字段名
            severity_issues = [i for i in issues if i.get("severity") == severity or i.get("priority") == severity]
            if severity_issues:
                issue_items = []
                for i, issue in enumerate(severity_issues[:3], 1):  # 每级最多显示3条
                    fix_tip = issue.get("how_to_fix", issue.get("suggestion", ""))
                    example = issue.get("example_after", issue.get("after", ""))
                    impact = issue.get("why_it_matters", issue.get("impact", ""))
                    gate = issue.get("gate") or issue.get("hiring_gate") or issue.get("affected_gate")
                    issue_items.append(f'''
                    <div class="issue-item">
                        <div class="issue-title">{i}. {issue.get("title", "")}</div>
                        {f'<div class="issue-gate">{L("gate_label")}{gate}</div>' if gate else ''}
                        <div class="issue-why">{L("issue_impact")}{impact}</div>
                        {f'<div class="issue-fix">{L("issue_fix")}{fix_tip}</div>' if fix_tip else ''}
                        {f'<div class="issue-example">{L("issue_example")}{example}</div>' if example else ''}
                    </div>
                    ''')
                issue_sections.append(f'''
                <div class="issue-section">
                    <h4 style="color: {color}">{label} {L("issue_count").format(N=len(severity_issues))}</h4>
                    {''.join(issue_items)}
                </div>
                ''')
        
        issues_html = '\n'.join(issue_sections) if issue_sections else f'<p>{L("empty_issues")}</p>'
        
        # 生成优势列表 - 支持字符串列表和对象列表
        strength_items = []
        for s in strengths[:5]:  # 最多显示5条
            if isinstance(s, str):
                # 字符串格式：直接使用
                strength_items.append(f'''
            <div class="strength-item">
                <span class="strength-icon">✓</span>
                <div>
                    <div class="strength-title">{L("strength_fallback")}</div>
                    <div class="strength-evidence">{s}</div>
                </div>
            </div>
            ''')
            else:
                # 对象格式：提取title和evidence
                strength_items.append(f'''
            <div class="strength-item">
                <span class="strength-icon">✓</span>
                <div>
                    <div class="strength-title">{s.get("title", "")}</div>
                    <div class="strength-evidence">{s.get("evidence", "")}</div>
                </div>
            </div>
            ''')
        strengths_html = '\n'.join(strength_items) if strength_items else f'<p>{L("empty_strengths")}</p>'
        
        # 生成快速改进建议 - 支持字符串列表和对象列表
        quick_win_items = []
        for qw in quick_wins[:5]:
            if isinstance(qw, str):
                # 字符串格式：直接使用
                quick_win_items.append(f'''
            <div class="quick-win-item">
                <div class="quick-win-title">{L("quick_win_fallback")}</div>
                <p>{qw}</p>
            </div>
            ''')
            else:
                # 对象格式：提取title和steps
                steps = qw.get("steps", [])
                steps_html = '<ol>' + ''.join([f'<li>{step}</li>' for step in steps]) + '</ol>' if steps else ''
                quick_win_items.append(f'''
            <div class="quick-win-item">
                <div class="quick-win-title">{qw.get("title", "")}</div>
                {steps_html}
            </div>
            ''')
        quick_wins_html = '\n'.join(quick_win_items) if quick_win_items else f'<p>{L("empty_quick_wins")}</p>'

        # 生成行动清单：优先使用显式 action_plan；没有时从问题清单推导
        if not action_plan:
            priority_rank = {"P0": 0, "P1": 1, "P2": 2}
            action_plan = []
            for issue in sorted(
                issues,
                key=lambda x: priority_rank.get(x.get("severity") or x.get("priority"), 9)
            )[:5]:
                action_plan.append({
                    "priority": issue.get("severity") or issue.get("priority") or "P1",
                    "task": issue.get("title", L("action_item_fallback")),
                    "why": issue.get("why_it_matters", issue.get("impact", "")),
                    "fix": issue.get("how_to_fix", issue.get("suggestion", ""))
                })

        action_items = []
        for idx, item in enumerate(action_plan[:5], 1):
            priority = item.get("priority", "P1")
            task = item.get("task", item.get("title", L("action_item_fallback")))
            why = item.get("why", item.get("why_it_matters", ""))
            fix = item.get("fix", item.get("how_to_fix", item.get("suggestion", "")))
            gain = item.get("expected_score_gain")
            blocked_by = item.get("blocked_by")
            detail_bits = []
            if why:
                detail_bits.append(f'{L("action_impact")}{why}')
            if fix:
                detail_bits.append(f'{L("action_fix")}{fix}')
            if blocked_by:
                detail_bits.append(f'{L("action_needs")}{blocked_by}')
            if gain:
                detail_bits.append(L("action_gain").format(g=gain))
            action_items.append(f'''
            <div class="action-item">
                <div class="action-index">{idx}</div>
                <div>
                    <div class="action-title"><span class="action-priority">{priority}</span>{task}</div>
                    {''.join([f'<div class="action-detail">{bit}</div>' for bit in detail_bits])}
                </div>
            </div>
            ''')
        action_plan_html = '\n'.join(action_items) if action_items else f'<p>{L("empty_action_plan")}</p>'

        # 招聘门槛解释：把简历问题翻译成真实招聘链路里的 gate
        gate_cards = []
        for gate in hiring_gates[:8]:
            if isinstance(gate, str):
                gate_cards.append(f'<div class="gate-card"><div class="gate-name">{gate}</div></div>')
                continue
            gate_name = gate.get("gate") or gate.get("name") or gate.get("stage") or ""
            evaluator = gate.get("evaluator") or gate.get("owner") or gate.get("decision_maker") or ""
            risk = gate.get("risk_level") or gate.get("pass_risk") or gate.get("status") or ""
            evidence = gate.get("evidence") or gate.get("evidence_strength") or ""
            gaps = gate.get("gaps") or gate.get("gap") or []
            if isinstance(gaps, list):
                gaps_text = "；".join(str(g) for g in gaps if g)
            else:
                gaps_text = str(gaps)
            next_action = gate.get("next_action") or gate.get("action") or gate.get("next_step") or ""
            gate_cards.append(f'''
            <div class="gate-card">
                <div class="gate-head">
                    <div class="gate-name">{gate_name}</div>
                    {f'<span class="gate-risk">{risk}</span>' if risk else ''}
                </div>
                {f'<div class="gate-line"><strong>{L("gate_evaluator")}</strong>{evaluator}</div>' if evaluator else ''}
                {f'<div class="gate-line"><strong>{L("gate_evidence")}</strong>{evidence}</div>' if evidence else ''}
                {f'<div class="gate-line"><strong>{L("gate_gaps")}</strong>{gaps_text}</div>' if gaps_text else ''}
                {f'<div class="gate-line"><strong>{L("gate_next")}</strong>{next_action}</div>' if next_action else ''}
            </div>
            ''')
        hiring_gates_html = '\n'.join(gate_cards) if gate_cards else f'<p>{L("empty_hiring_gates")}</p>'

        # Evidence Matrix：JD -> 简历证据 -> 面试故事，缺失项只提补充问题
        matrix_rows = []
        for row in evidence_matrix[:12]:
            if isinstance(row, str):
                matrix_rows.append(f'<tr><td colspan="6">{row}</td></tr>')
                continue
            requirement = row.get("requirement") or row.get("skill") or row.get("content") or ""
            gate = row.get("gate") or row.get("hiring_gate") or ""
            status = row.get("status") or row.get("evidence_status") or ""
            resume_evidence = row.get("resume_evidence") or row.get("evidence") or ""
            interview_story = row.get("interview_story") or row.get("story") or ""
            question = row.get("next_question") or row.get("question") or row.get("missing_info") or ""
            matrix_rows.append(f'''
                            <tr>
                                <td>{requirement}</td>
                                <td>{gate}</td>
                                <td>{status}</td>
                                <td>{resume_evidence}</td>
                                <td>{interview_story}</td>
                                <td>{question}</td>
                            </tr>
            ''')
        evidence_matrix_html = f'''
                <div class="table-container">
                    <table class="evidence-table">
                        <thead>
                            <tr>
                                <th>{L("evidence_requirement")}</th>
                                <th>{L("evidence_gate")}</th>
                                <th>{L("evidence_status")}</th>
                                <th>{L("evidence_resume")}</th>
                                <th>{L("evidence_interview")}</th>
                                <th>{L("evidence_question")}</th>
                            </tr>
                        </thead>
                        <tbody>
                            {''.join(matrix_rows)}
                        </tbody>
                    </table>
                </div>
        ''' if matrix_rows else f'<p>{L("empty_evidence_matrix")}</p>'
        
        # ATS 分析 - 支持多种字段名
        ats_risk = ats_data.get("ats_risk_level", "medium")
        ats_risk_text = {"low": L("risk_low"), "medium": L("risk_medium"), "high": L("risk_high")}.get(ats_risk, L("risk_medium"))
        ats_risk_color = {"low": "#2e7d32", "medium": "#b26a00", "high": "#c62828"}.get(ats_risk, "#b26a00")
        # 支持 coverage 和 keyword_coverage_pct 两种字段名
        keyword_coverage = ats_data.get("keyword_coverage_pct") or ats_data.get("coverage") or 0
        # 支持 missing_keywords 和 missing 两种字段名
        missing_keywords = ats_data.get("missing_keywords") or ats_data.get("missing") or []
        
        missing_kw_html = ''
        if missing_keywords:
            missing_kw_html = f'''
            <div class="missing-keywords">
                <strong>{L("ats_missing_prefix")}</strong>{', '.join(missing_keywords[:10])}
                {L("ats_missing_more").format(N=len(missing_keywords) - 10) if len(missing_keywords) > 10 else ''}
            </div>
            '''
        
        # 完整的 HTML
        html_lang = "en-US" if LANG == "en" else "zh-CN"
        html_content = f'''<!DOCTYPE html>
<html lang="{html_lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{L("report_title")}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ 
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
            background: #f5f5f5; 
            padding: 20px; 
            line-height: 1.6;
            color: #333;
        }}
        .container {{ 
            max-width: 900px; 
            margin: 0 auto; 
            background: white; 
            border-radius: 8px; 
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            overflow: hidden;
        }}
        .header {{ 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            color: white; 
            padding: 40px 30px; 
            text-align: center;
        }}
        .header h1 {{ font-size: 32px; margin-bottom: 15px; }}
        .score-display {{ font-size: 48px; font-weight: bold; margin: 20px 0; }}
        .score-level {{ 
            display: inline-block; 
            padding: 8px 20px; 
            border-radius: 20px; 
            font-size: 14px;
            background: {level_color};
            color: white;
        }}
        .content {{ padding: 30px; }}
        .section {{ margin-bottom: 30px; }}
        .section h2 {{ 
            color: #667eea; 
            border-bottom: 2px solid #667eea; 
            padding-bottom: 10px; 
            margin-bottom: 20px;
            font-size: 20px;
        }}
        .radar-chart {{ text-align: center; margin: 20px 0; }}
        .radar-chart svg {{ max-width: 350px; }}
        
        .dimension-table {{ width: 100%; border-collapse: collapse; }}
        .dimension-table td {{ padding: 12px; border-bottom: 1px solid #eee; }}
        .dimension-table td:first-child {{ width: 120px; font-weight: 500; }}
        .dimension-table td:last-child {{ width: 80px; text-align: right; }}
        .score-bar {{ width: 200px; height: 8px; background: #e0e0e0; border-radius: 4px; overflow: hidden; }}
        .score-fill {{ height: 100%; border-radius: 4px; }}
        
        .issue-section {{ margin-bottom: 20px; padding: 15px; background: #f9f9f9; border-radius: 6px; }}
        .issue-section h4 {{ margin-bottom: 15px; font-size: 16px; }}
        .issue-item {{ 
            background: white; 
            padding: 12px; 
            margin-bottom: 10px; 
            border-radius: 4px;
            border-left: 3px solid #f44336;
        }}
        .issue-title {{ font-weight: 600; margin-bottom: 5px; }}
        .issue-gate {{ color: #3949ab; font-size: 13px; font-weight: 600; margin-bottom: 5px; }}
        .issue-why {{ color: #666; font-size: 14px; margin-bottom: 5px; }}
        .issue-fix {{ color: #2196f3; font-size: 14px; margin-top: 8px; }}
        .issue-example {{ 
            background: #f0f7ff; 
            padding: 8px; 
            margin-top: 8px; 
            border-radius: 3px;
            font-size: 13px;
            color: #666;
        }}
        
        .strength-item {{ 
            display: flex; 
            align-items: flex-start; 
            padding: 12px; 
            margin-bottom: 10px;
            background: #f0f9f0;
            border-radius: 6px;
        }}
        .strength-icon {{ 
            color: #4caf50; 
            font-size: 20px; 
            margin-right: 10px;
            font-weight: bold;
        }}
        .strength-title {{ font-weight: 600; color: #2e7d32; }}
        .strength-evidence {{ color: #666; font-size: 14px; margin-top: 3px; }}
        
        .quick-win-item {{ 
            padding: 15px; 
            margin-bottom: 12px;
            background: #fff8e1;
            border-radius: 6px;
            border-left: 3px solid #ffc107;
        }}
        .quick-win-title {{ font-weight: 600; margin-bottom: 8px; color: #c2410c; }}
        .quick-win-item ol {{ margin-left: 20px; margin-top: 8px; }}
        .quick-win-item li {{ margin-bottom: 5px; color: #666; }}
        
        .ats-section {{ 
            padding: 20px; 
            background: #f5f5f5; 
            border-radius: 6px;
            margin-top: 15px;
        }}
        .ats-risk {{ 
            display: inline-block; 
            padding: 5px 15px; 
            border-radius: 4px; 
            color: white;
            font-weight: 600;
            background: {ats_risk_color};
        }}
        .keyword-coverage {{ 
            font-size: 24px; 
            font-weight: bold; 
            color: #667eea;
            margin: 10px 0;
        }}
        .missing-keywords {{ 
            margin-top: 10px; 
            padding: 10px; 
            background: #ffebee;
            border-radius: 4px;
            color: #c62828;
        }}
        
        .footer {{ 
            text-align: center; 
            padding: 20px; 
            color: #999; 
            font-size: 12px;
            border-top: 1px solid #eee;
        }}
        
        .stats-grid {{ 
            display: grid; 
            grid-template-columns: repeat(3, 1fr); 
            gap: 15px; 
            margin: 20px 0;
        }}
        .stat-card {{ 
            text-align: center; 
            padding: 15px; 
            background: #f9f9f9; 
            border-radius: 6px;
        }}
        .stat-number {{ font-size: 28px; font-weight: bold; }}
        .stat-label {{ color: #666; font-size: 14px; margin-top: 5px; }}

        .action-item {{
            display: grid;
            grid-template-columns: 36px 1fr;
            gap: 12px;
            padding: 14px;
            margin-bottom: 12px;
            background: #f7f9ff;
            border: 1px solid #e3e8ff;
            border-radius: 6px;
        }}
        .action-index {{
            width: 28px;
            height: 28px;
            border-radius: 50%;
            background: #667eea;
            color: white;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
        }}
        .action-title {{ font-weight: 700; color: #263238; margin-bottom: 4px; }}
        .action-priority {{
            display: inline-block;
            margin-right: 8px;
            padding: 2px 8px;
            border-radius: 12px;
            background: #e8eaf6;
            color: #3949ab;
            font-size: 12px;
        }}
        .action-detail {{ color: #666; font-size: 14px; margin-top: 3px; }}
        .gate-card {{
            padding: 16px;
            margin-bottom: 12px;
            border: 1px solid #e3e8ff;
            border-left: 4px solid #667eea;
            border-radius: 6px;
            background: #fbfcff;
        }}
        .gate-head {{
            display: flex;
            justify-content: space-between;
            gap: 12px;
            margin-bottom: 8px;
        }}
        .gate-name {{ font-weight: 700; color: #263238; }}
        .gate-risk {{
            align-self: flex-start;
            padding: 2px 8px;
            border-radius: 12px;
            background: #fff3e0;
            color: #b26a00;
            font-size: 12px;
            font-weight: 700;
        }}
        .gate-line {{ color: #555; font-size: 14px; margin-top: 5px; }}
        .table-container {{ overflow-x: auto; }}
        .evidence-table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
        .evidence-table th, .evidence-table td {{
            padding: 10px;
            border-bottom: 1px solid #eee;
            vertical-align: top;
            text-align: left;
        }}
        .evidence-table th {{ background: #f7f9ff; color: #3949ab; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 {L("report_title")}</h1>
            <div style="font-size: 14px; opacity: 0.9; margin-bottom: 10px;">{L("overall_score")}</div>
            <div class="score-display">{overall_score}<span style="font-size:24px">/100</span></div>
            <span class="score-level">{L("grade").format(score_level=score_level)}</span>
        </div>
        
        <div class="content">
            <!-- Stats overview -->
            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-number" style="color: #f44336">{p0_count}</div>
                    <div class="stat-label">{L("stat_p0")}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number" style="color: #ff9800">{p1_count}</div>
                    <div class="stat-label">{L("stat_p1")}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number" style="color: #2196f3">{p2_count}</div>
                    <div class="stat-label">{L("stat_p2")}</div>
                </div>
            </div>
            
            <!-- Six-dimension scores -->
            <div class="section">
                <h2>{L("section_dimensions")}</h2>
                <div class="radar-chart">
                    {radar_svg}
                </div>
                <table class="dimension-table">
                    {dimension_table}
                </table>
            </div>

            <!-- Action plan -->
            <div class="section">
                <h2>{L("section_action_plan")}</h2>
                {action_plan_html}
            </div>

            <!-- Hiring gates -->
            <div class="section">
                <h2>{L("section_hiring_gates")}</h2>
                {hiring_gates_html}
            </div>

            <!-- Evidence matrix -->
            <div class="section">
                <h2>{L("section_evidence_matrix")}</h2>
                {evidence_matrix_html}
            </div>
            
            <!-- ATS & keyword analysis -->
            <div class="section">
                <h2>{L("section_ats")}</h2>
                <div class="ats-section">
                    <div>{L("ats_risk_prefix")}<span class="ats-risk">{ats_risk_text}</span></div>
                    <div class="keyword-coverage">{L("ats_coverage_prefix")}{keyword_coverage}%</div>
                    {missing_kw_html}
                </div>
            </div>
            
            <!-- Issues -->
            <div class="section">
                <h2>{L("section_issues")}</h2>
                {issues_html}
            </div>
            
            <!-- Strengths -->
            <div class="section">
                <h2>{L("section_strengths")}</h2>
                {strengths_html}
            </div>
            
            <!-- Quick wins -->
            <div class="section">
                <h2>{L("section_quick_wins")}</h2>
                {quick_wins_html}
            </div>
        </div>
        
        <div class="footer">
            {L("footer")}
        </div>
    </div>
</body>
</html>'''
        
        # 写入文件
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return {
            "success": True,
            "output_path": output_path,
            "overall_score": overall_score,
            "score_level": score_level,
            "issues_count": len(issues),
            "strengths_count": len(strengths)
        }
        
    except Exception as e:
        return {
            "error": f"生成报告失败: {str(e)}",
            "exit_code": 3
        }


def main():
    # 轻量参数解析：保留两个位置参数 <json> <html> 的既有行为，
    # 额外支持可选的 --skill-root <dir>（不影响默认调用方式）。
    args = sys.argv[1:]
    skill_root = None
    language = None
    positional = []
    i = 0
    while i < len(args):
        a = args[i]
        if a in ("--language", "-l"):
            if i + 1 < len(args):
                language = args[i + 1]
                i += 2
                continue
            print(json.dumps({"error": "--language 需要一个参数 (zh|en)", "exit_code": 1}, ensure_ascii=False))
            sys.exit(1)
        elif a.startswith("--language="):
            language = a.split("=", 1)[1]
            i += 1
            continue
        elif a.startswith("-l="):
            language = a.split("=", 1)[1]
            i += 1
            continue
        if a == "--skill-root":
            if i + 1 < len(args):
                skill_root = args[i + 1]
                i += 2
                continue
            else:
                print(json.dumps({
                    "error": "--skill-root 需要一个目录参数",
                    "exit_code": 1
                }, ensure_ascii=False))
                sys.exit(1)
        elif a.startswith("--skill-root="):
            skill_root = a.split("=", 1)[1]
            i += 1
            continue
        else:
            positional.append(a)
            i += 1

    if len(positional) < 2:
        print(json.dumps({
            "error": "用法: python generate_visual_report.py <diagnosis_json_path> <output_html_path> [--skill-root <dir>]",
            "exit_code": 1
        }, ensure_ascii=False))
        sys.exit(1)

    json_path = positional[0]
    output_path = positional[1]

    # 检查输入文件
    if not os.path.exists(json_path):
        print(json.dumps({
            "error": f"诊断数据文件不存在: {json_path}",
            "exit_code": 5
        }, ensure_ascii=False))
        sys.exit(1)
    
    # 读取诊断数据
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            diagnosis_data = json.load(f)
    except json.JSONDecodeError as e:
        print(json.dumps({
            "error": f"JSON解析失败: {str(e)}",
            "exit_code": 4
        }, ensure_ascii=False))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({
            "error": f"读取文件失败: {str(e)}",
            "exit_code": 3
        }, ensure_ascii=False))
        sys.exit(1)
    
    # 生成报告
    result = generate_html_report(diagnosis_data, output_path, skill_root=skill_root, language=language)
    
    # 输出结果
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    if result.get("success"):
        sys.exit(0)
    else:
        sys.exit(result.get("exit_code", 1))


if __name__ == "__main__":
    main()
