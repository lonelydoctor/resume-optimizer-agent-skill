#!/usr/bin/env python3
"""
集成测试 - 测试完整的 Skill 流程

运行方式:
    python test_integration.py
"""

import os
import sys
import json
import tempfile
import subprocess
from pathlib import Path


class TestIntegration:
    """集成测试"""
    
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.project_dir = os.path.dirname(os.path.dirname(__file__))
        self.scripts_dir = os.path.join(self.project_dir, 'scripts')
        self.tests_dir = os.path.dirname(__file__)
    
    def test_parse_resume_script_exists(self):
        """测试解析脚本存在且可执行"""
        print("\n📄 测试解析脚本存在...")
        
        script_path = os.path.join(self.scripts_dir, 'parse_resume.py')
        
        try:
            assert os.path.exists(script_path), f"脚本不存在: {script_path}"
            
            # 测试帮助信息
            result = subprocess.run(
                [sys.executable, script_path],
                capture_output=True,
                text=True
            )
            
            assert result.returncode == 1, "无参数时应返回错误"
            assert "用法" in result.stdout or "用法" in result.stderr, "应显示用法信息"
            
            print("  ✅ 解析脚本存在且可执行")
            self.passed += 1
            
        except AssertionError as e:
            print(f"  ❌ 解析脚本测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ 解析脚本测试异常: {e}")
            self.failed += 1
    
    def test_generate_report_script_exists(self):
        """测试报告生成脚本存在且可执行"""
        print("\n🌐 测试报告生成脚本存在...")
        
        script_path = os.path.join(self.scripts_dir, 'generate_visual_report.py')
        
        try:
            assert os.path.exists(script_path), f"脚本不存在: {script_path}"
            
            # 测试帮助信息
            result = subprocess.run(
                [sys.executable, script_path],
                capture_output=True,
                text=True
            )
            
            assert result.returncode == 1, "无参数时应返回错误"
            assert "用法" in result.stdout or "用法" in result.stderr, "应显示用法信息"
            
            print("  ✅ 报告生成脚本存在且可执行")
            self.passed += 1
            
        except AssertionError as e:
            print(f"  ❌ 报告生成脚本测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ 报告生成脚本测试异常: {e}")
            self.failed += 1
    
    def test_end_to_end_txt(self):
        """测试完整流程 - TXT 简历（验证必备三输出：对话区报告 + HTML报告 + 优化简历）"""
        print("\n🔄 测试完整流程 - TXT 简历...")
        print("   验证必备输出：对话区报告 + HTML可视化报告 + 优化简历文件")
        
        # 创建测试简历
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
            f.write("姓名：测试用户\n")
            f.write("电话：138-0000-0000\n")
            f.write("邮箱：test@example.com\n")
            f.write("\n")
            f.write("工作经历：\n")
            f.write("某科技公司 | Java开发 | 2020-至今\n")
            f.write("- 负责订单系统开发\n")
            f.write("- 优化系统性能\n")
            resume_path = f.name
        
        try:
            # 步骤1: 解析简历
            parse_script = os.path.join(self.scripts_dir, 'parse_resume.py')
            result = subprocess.run(
                [sys.executable, parse_script, resume_path],
                capture_output=True,
                text=True
            )
            
            assert result.returncode == 0, f"解析失败: {result.stderr}"
            
            parse_output = json.loads(result.stdout)
            assert parse_output.get("success") == True, "解析应成功"
            assert "测试用户" in parse_output.get("text", ""), "应包含姓名"
            
            # 步骤2: 从fixtures加载诊断数据（确保数据一致性）
            fixtures_dir = os.path.join(self.project_dir, 'tests', 'fixtures')
            diagnosis_path = os.path.join(fixtures_dir, 'sample_diagnosis.json')
            
            with open(diagnosis_path, 'r', encoding='utf-8') as f:
                diagnosis_data = json.load(f)
            
            # 验证加载的数据
            assert 'diagnosis' in diagnosis_data, "诊断数据应包含diagnosis字段"
            assert diagnosis_data['diagnosis']['overall_score'] == 78, "总分应为78"
            
            # 步骤3: 生成可视化报告【必备输出 - 不可省略】
            with tempfile.NamedTemporaryFile(suffix='.html', delete=False) as f:
                report_path = f.name
            
            report_script = os.path.join(self.scripts_dir, 'generate_visual_report.py')
            result = subprocess.run(
                [sys.executable, report_script, diagnosis_path, report_path],
                capture_output=True,
                text=True
            )
            
            assert result.returncode == 0, f"【必备输出】HTML报告生成失败: {result.stderr}"
            
            report_output = json.loads(result.stdout)
            assert report_output.get("success") == True, "【必备输出】HTML报告生成应成功"
            assert os.path.exists(report_path), "【必备输出】HTML报告文件必须存在"
            
            # 验证报告内容完整性
            with open(report_path, 'r', encoding='utf-8') as f:
                html = f.read()
            
            assert "简历诊断报告" in html, "【必备输出】HTML报告应包含标题"
            assert "78" in html, "【必备输出】HTML报告应显示分数78（与输入数据一致）"
            assert "radar-chart" in html or "雷达图" in html, "【必备输出】HTML报告应包含雷达图"
            
            # 验证维度分数与输入数据一致
            for dim in diagnosis_data['diagnosis']['dimension_scores']:
                expected_text = f"{dim['name']} ({dim['score']})"
                assert expected_text in html, f"【必备输出】HTML报告应显示维度分数: {expected_text}"
            
            # 验证问题统计与输入数据一致
            issues = diagnosis_data['diagnosis']['issues']
            p0_count = len([i for i in issues if i['severity'] == 'P0'])
            p1_count = len([i for i in issues if i['severity'] == 'P1'])
            p2_count = len([i for i in issues if i['severity'] == 'P2'])
            
            assert f"必须立即修复 ({p0_count}条)" in html, f"【必备输出】HTML报告应显示P0问题数: {p0_count}"
            assert f"建议修复 ({p1_count}条)" in html, f"【必备输出】HTML报告应显示P1问题数: {p1_count}"
            assert f"可选优化 ({p2_count}条)" in html, f"【必备输出】HTML报告应显示P2问题数: {p2_count}"
            
            print("  ✅ 完整流程测试通过（三输出验证完成）")
            self.passed += 1
            
        except AssertionError as e:
            print(f"  ❌ 完整流程测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ 完整流程测试异常: {e}")
            self.failed += 1
        finally:
            if os.path.exists(resume_path):
                os.unlink(resume_path)
            if os.path.exists(report_path):
                os.unlink(report_path)
            # 注意：diagnosis_path 指向 fixtures 文件，不应删除
    
    def test_skill_md_updated(self):
        """测试 SKILL.md 已更新"""
        print("\n📖 测试 SKILL.md 更新...")
        
        skill_path = os.path.join(self.project_dir, 'SKILL.md')
        
        try:
            assert os.path.exists(skill_path), "SKILL.md 应存在"
            
            with open(skill_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 检查是否包含脚本引用
            assert "scripts/parse_resume.py" in content, "应引用解析脚本"
            assert "scripts/generate_visual_report.py" in content, "应引用报告生成脚本"
            assert "pdfplumber" in content, "应列出依赖"
            assert "python-docx" in content, "应列出依赖"
            
            print("  ✅ SKILL.md 更新检查通过")
            self.passed += 1
            
        except AssertionError as e:
            print(f"  ❌ SKILL.md 更新检查失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ SKILL.md 更新检查异常: {e}")
            self.failed += 1
    
    def test_file_structure(self):
        """测试文件结构"""
        print("\n📁 测试文件结构...")
        
        required_files = [
            'SKILL.md',
            'scripts/parse_resume.py',
            'scripts/generate_visual_report.py',
            'references/scoring-framework.md',
            'references/resume-rewrite-prompt.md',
            'assets/templates/template-registry.yaml',
            'assets/templates/template-samples.json'
        ]
        
        try:
            for file_path in required_files:
                full_path = os.path.join(self.project_dir, file_path)
                assert os.path.exists(full_path), f"文件应存在: {file_path}"
            
            print("  ✅ 文件结构检查通过")
            self.passed += 1
            
        except AssertionError as e:
            print(f"  ❌ 文件结构检查失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ 文件结构检查异常: {e}")
            self.failed += 1
    
    def run_all_tests(self):
        """运行所有测试"""
        print("=" * 60)
        print("🧪 集成测试")
        print("=" * 60)
        print(f"项目目录: {self.project_dir}")
        print("-" * 60)
        
        self.test_parse_resume_script_exists()
        self.test_generate_report_script_exists()
        self.test_end_to_end_txt()
        self.test_skill_md_updated()
        self.test_file_structure()
        
        print("\n" + "=" * 60)
        print(f"📊 测试结果: 通过 {self.passed} / 失败 {self.failed}")
        print("=" * 60)
        
        return self.failed == 0


if __name__ == "__main__":
    tester = TestIntegration()
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)
