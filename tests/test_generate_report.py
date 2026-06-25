#!/usr/bin/env python3
"""
可视化报告生成脚本测试

HTML 可视化诊断报告是 Skill 的【必备输出】，不可省略。
本测试文件验证报告生成的完整性和正确性。

运行方式:
    python test_generate_report.py
"""

import os
import sys
import json
import tempfile
from pathlib import Path

# 添加脚本目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from generate_visual_report import generate_html_report


class TestGenerateReport:
    """测试可视化报告生成 - 验证必备输出要求"""
    
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.test_dir = os.path.dirname(__file__)
        self.fixtures_dir = os.path.join(self.test_dir, 'fixtures')
    
    def test_html_generation(self):
        """测试 HTML 报告生成"""
        print("\n🌐 测试 HTML 报告生成...")
        
        # 加载样本数据
        diagnosis_path = os.path.join(self.fixtures_dir, 'sample_diagnosis.json')
        
        if not os.path.exists(diagnosis_path):
            print(f"  ❌ 样本文件不存在: {diagnosis_path}")
            self.failed += 1
            return
        
        with open(diagnosis_path, 'r', encoding='utf-8') as f:
            diagnosis_data = json.load(f)
        
        # 创建临时输出文件
        with tempfile.NamedTemporaryFile(suffix='.html', delete=False) as f:
            output_path = f.name
        
        try:
            result = generate_html_report(diagnosis_data, output_path)
            
            assert result.get("success") == True, "报告生成应成功"
            assert os.path.exists(output_path), "输出文件应存在"
            assert result.get("overall_score") == 78, "总分应为78"
            assert result.get("score_level") == "B", "等级应为B"
            
            # 验证 HTML 内容
            with open(output_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            assert "简历诊断报告" in html_content, "应包含标题"
            assert "六维度评分" in html_content, "应包含六维度评分标题"
            assert "radar-chart" in html_content, "应包含雷达图"
            assert "78" in html_content, "应显示分数78"
            
            print("  ✅ HTML报告生成测试通过")
            self.passed += 1
            
        except AssertionError as e:
            print(f"  ❌ HTML报告生成测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ HTML报告生成测试异常: {e}")
            self.failed += 1
        finally:
            if os.path.exists(output_path):
                os.unlink(output_path)
    
    def test_radar_chart_generation(self):
        """测试雷达图生成"""
        print("\n📊 测试雷达图生成...")
        
        diagnosis_path = os.path.join(self.fixtures_dir, 'sample_diagnosis.json')
        
        with open(diagnosis_path, 'r', encoding='utf-8') as f:
            diagnosis_data = json.load(f)
        
        with tempfile.NamedTemporaryFile(suffix='.html', delete=False) as f:
            output_path = f.name
        
        try:
            result = generate_html_report(diagnosis_data, output_path)
            
            with open(output_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # 检查 SVG 雷达图
            assert "<svg" in html_content, "应包含 SVG 元素"
            assert "polygon" in html_content, "应包含多边形（雷达图数据区域）"
            assert "专业吻合度" in html_content, "应显示维度名称"
            
            print("  ✅ 雷达图生成测试通过")
            self.passed += 1
            
        except AssertionError as e:
            print(f"  ❌ 雷达图生成测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ 雷达图生成测试异常: {e}")
            self.failed += 1
        finally:
            if os.path.exists(output_path):
                os.unlink(output_path)
    
    def test_issue_display(self):
        """测试问题列表显示"""
        print("\n📋 测试问题列表显示...")
        
        diagnosis_path = os.path.join(self.fixtures_dir, 'sample_diagnosis.json')
        
        with open(diagnosis_path, 'r', encoding='utf-8') as f:
            diagnosis_data = json.load(f)
        
        with tempfile.NamedTemporaryFile(suffix='.html', delete=False) as f:
            output_path = f.name
        
        try:
            result = generate_html_report(diagnosis_data, output_path)
            
            with open(output_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # 检查问题列表
            assert "问题清单" in html_content, "应包含问题清单标题"
            assert "工作成果缺少数据支撑" in html_content, "应显示具体问题"
            assert "P0" in html_content or "严重" in html_content, "应显示问题级别"
            
            # 检查结果统计
            assert result.get("issues_count") == 6, "问题数量应为6"
            
            print("  ✅ 问题列表显示测试通过")
            self.passed += 1
            
        except AssertionError as e:
            print(f"  ❌ 问题列表显示测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ 问题列表显示测试异常: {e}")
            self.failed += 1
        finally:
            if os.path.exists(output_path):
                os.unlink(output_path)
    
    def test_ats_section(self):
        """测试 ATS 分析部分"""
        print("\n🔍 测试 ATS 分析部分...")
        
        diagnosis_path = os.path.join(self.fixtures_dir, 'sample_diagnosis.json')
        
        with open(diagnosis_path, 'r', encoding='utf-8') as f:
            diagnosis_data = json.load(f)
        
        with tempfile.NamedTemporaryFile(suffix='.html', delete=False) as f:
            output_path = f.name
        
        try:
            result = generate_html_report(diagnosis_data, output_path)
            
            with open(output_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # 检查 ATS 部分
            assert "ATS" in html_content, "应包含 ATS 相关内容"
            assert "65%" in html_content or "65" in html_content, "应显示关键词覆盖率"
            assert "中风险" in html_content, "应显示风险等级"
            
            print("  ✅ ATS分析部分测试通过")
            self.passed += 1
            
        except AssertionError as e:
            print(f"  ❌ ATS分析部分测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ ATS分析部分测试异常: {e}")
            self.failed += 1
        finally:
            if os.path.exists(output_path):
                os.unlink(output_path)

    def test_hiring_gates_and_evidence_matrix(self):
        """测试招聘门槛解释与 Evidence Matrix 渲染"""
        print("\n🧭 测试招聘门槛解释与 Evidence Matrix...")

        diagnosis_path = os.path.join(self.fixtures_dir, 'sample_diagnosis.json')

        with open(diagnosis_path, 'r', encoding='utf-8') as f:
            diagnosis_data = json.load(f)

        with tempfile.NamedTemporaryFile(suffix='.html', delete=False) as f:
            output_path = f.name

        try:
            result = generate_html_report(diagnosis_data, output_path)

            with open(output_path, 'r', encoding='utf-8') as f:
                html_content = f.read()

            assert result.get("success") == True, "报告应成功生成"
            assert "招聘门槛解释" in html_content, "应包含招聘门槛解释"
            assert "证据矩阵" in html_content, "应包含 Evidence Matrix/证据矩阵"
            assert "HR 首筛" in html_content, "应显示 HR 首筛 gate"
            assert "ATS/JD" in html_content, "应显示 ATS/JD gate"
            assert "个人贡献边界" in html_content, "应显示缺失证据或补充问题"

            print("  ✅ 招聘门槛与证据矩阵测试通过")
            self.passed += 1

        except AssertionError as e:
            print(f"  ❌ 招聘门槛与证据矩阵测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ 招聘门槛与证据矩阵测试异常: {e}")
            self.failed += 1
        finally:
            if os.path.exists(output_path):
                os.unlink(output_path)
    
    def test_invalid_json(self):
        """测试无效 JSON 处理"""
        print("\n❌ 测试无效 JSON 处理...")
        
        invalid_data = {"invalid": "data", "missing": "required fields"}
        
        with tempfile.NamedTemporaryFile(suffix='.html', delete=False) as f:
            output_path = f.name
        
        try:
            # 应该能处理缺失字段的情况
            result = generate_html_report(invalid_data, output_path)
            
            # 使用默认值继续生成
            assert result.get("success") == True, "应使用默认值继续生成"
            
            print("  ✅ 无效JSON处理测试通过")
            self.passed += 1
            
        except Exception as e:
            print(f"  ❌ 无效JSON处理测试失败: {e}")
            self.failed += 1
        finally:
            if os.path.exists(output_path):
                os.unlink(output_path)
    
    def test_empty_data(self):
        """测试空数据处理"""
        print("\n📭 测试空数据处理...")
        
        empty_data = {
            "diagnosis": {
                "overall_score": 0,
                "score_level": "D",
                "dimension_scores": [],
                "ats_and_keywords": {},
                "issues": [],
                "strengths": [],
                "quick_wins": []
            }
        }
        
        with tempfile.NamedTemporaryFile(suffix='.html', delete=False) as f:
            output_path = f.name
        
        try:
            result = generate_html_report(empty_data, output_path)
            
            assert result.get("success") == True, "空数据应生成报告"
            assert os.path.exists(output_path), "输出文件应存在"
            
            print("  ✅ 空数据处理测试通过")
            self.passed += 1
            
        except Exception as e:
            print(f"  ❌ 空数据处理测试失败: {e}")
            self.failed += 1
        finally:
            if os.path.exists(output_path):
                os.unlink(output_path)
    
    def test_mandatory_report_requirements(self):
        """【必备输出验证】测试报告必须包含所有必备元素"""
        print("\n🔴 【必备输出验证】测试报告必须包含所有必备元素...")
        print("   HTML可视化报告是Skill必备输出，不可省略！")
        
        diagnosis_path = os.path.join(self.fixtures_dir, 'sample_diagnosis.json')
        
        with open(diagnosis_path, 'r', encoding='utf-8') as f:
            diagnosis_data = json.load(f)
        
        with tempfile.NamedTemporaryFile(suffix='.html', delete=False) as f:
            output_path = f.name
        
        try:
            result = generate_html_report(diagnosis_data, output_path)
            
            # 验证报告成功生成
            assert result.get("success") == True, "【必备】报告必须成功生成"
            assert os.path.exists(output_path), "【必备】报告文件必须存在"
            
            with open(output_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # 【必备】验证六维度雷达图
            assert "<svg" in html_content, "【必备】报告必须包含SVG雷达图"
            assert "polygon" in html_content, "【必备】雷达图必须包含数据多边形"
            
            # 【必备】验证评分卡片
            assert "总体评分" in html_content or "overall_score" in html_content, "【必备】报告必须包含评分卡片"
            assert str(result.get("overall_score")) in html_content, "【必备】报告必须显示具体分数"
            assert result.get("score_level") in html_content, "【必备】报告必须显示等级"
            
            # 【必备】验证问题列表
            assert "问题清单" in html_content or "issues" in html_content.lower(), "【必备】报告必须包含问题清单"
            
            # 【必备】验证六个维度
            dimensions = ["专业吻合度", "内容完整度", "阅读效率", "业绩证明度", "稳定性", "背书与潜力"]
            for dim in dimensions:
                assert dim in html_content, f"【必备】报告必须包含维度：{dim}"
            
            # 【必备】验证ATS分析（如果提供JD）
            if "ats_and_keywords" in diagnosis_data.get("diagnosis", {}):
                assert "ATS" in html_content or "关键词" in html_content, "【必备】报告必须包含ATS分析"
            
            print("  ✅ 【必备输出验证】所有必备元素检查通过")
            print(f"     - 六维度雷达图：✓")
            print(f"     - 评分卡片：✓")
            print(f"     - 问题清单：✓")
            print(f"     - ATS分析：✓")
            self.passed += 1
            
        except AssertionError as e:
            print(f"  ❌ 【必备输出验证】失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ 【必备输出验证】异常: {e}")
            self.failed += 1
        finally:
            if os.path.exists(output_path):
                os.unlink(output_path)
    
    def run_all_tests(self):
        """运行所有测试"""
        print("=" * 60)
        print("🧪 可视化报告生成脚本测试")
        print("=" * 60)
        print("\n⚠️  重要提示：HTML可视化报告是 Skill 的【必备输出】")
        print("    不可跳过或省略！\n")
        
        self.test_html_generation()
        self.test_radar_chart_generation()
        self.test_issue_display()
        self.test_ats_section()
        self.test_hiring_gates_and_evidence_matrix()
        self.test_invalid_json()
        self.test_empty_data()
        self.test_mandatory_report_requirements()
        
        print("\n" + "=" * 60)
        print(f"📊 测试结果: 通过 {self.passed} / 失败 {self.failed}")
        print("=" * 60)
        
        return self.failed == 0


if __name__ == "__main__":
    tester = TestGenerateReport()
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)
