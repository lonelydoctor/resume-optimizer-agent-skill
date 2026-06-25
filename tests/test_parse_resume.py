#!/usr/bin/env python3
"""
简历解析脚本测试

运行方式:
    python test_parse_resume.py
"""

import os
import sys
import json
import tempfile
from pathlib import Path

# 添加脚本目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from parse_resume import parse_txt, parse_pdf, parse_docx


class TestParseResume:
    """测试简历解析功能"""
    
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.test_dir = os.path.dirname(__file__)
    
    def test_txt_parsing(self):
        """测试 TXT 文件解析"""
        print("\n📄 测试 TXT 文件解析...")
        
        # 创建测试 TXT 文件
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
            f.write("姓名：张三\n")
            f.write("电话：138-0000-0000\n")
            f.write("工作经验：3年Java开发\n")
            temp_path = f.name
        
        try:
            result = parse_txt(temp_path)
            
            assert result.get("success") == True, "解析应成功"
            assert "张三" in result.get("text", ""), "应包含姓名"
            assert result.get("format") == "txt", "格式应为txt"
            assert result.get("encoding") == "utf-8", "编码应为utf-8"
            
            print("  ✅ TXT解析测试通过")
            self.passed += 1
        except AssertionError as e:
            print(f"  ❌ TXT解析测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ TXT解析测试异常: {e}")
            self.failed += 1
        finally:
            os.unlink(temp_path)
    
    def test_file_not_found(self):
        """测试文件不存在处理"""
        print("\n🔍 测试文件不存在处理...")
        
        result = parse_txt("/nonexistent/file.txt")
        
        try:
            assert "error" in result, "应返回错误信息"
            assert result.get("exit_code") == 5, "退出码应为5"
            
            print("  ✅ 文件不存在测试通过")
            self.passed += 1
        except AssertionError as e:
            print(f"  ❌ 文件不存在测试失败: {e}")
            self.failed += 1
    
    def test_empty_txt(self):
        """测试空 TXT 文件"""
        print("\n📭 测试空 TXT 文件...")
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("")  # 空文件
            temp_path = f.name
        
        try:
            result = parse_txt(temp_path)
            
            # 空文件应该可以正常读取
            assert result.get("success") == True, "空文件应解析成功"
            assert result.get("text") == "", "文本应为空"
            
            print("  ✅ 空文件测试通过")
            self.passed += 1
        except AssertionError as e:
            print(f"  ❌ 空文件测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ 空文件测试异常: {e}")
            self.failed += 1
        finally:
            os.unlink(temp_path)
    
    def test_pdf_parsing(self):
        """测试 PDF 文件解析（依赖 pdfplumber）"""
        print("\n📕 测试 PDF 文件解析...")
        
        # 检查依赖
        try:
            import pdfplumber
        except ImportError:
            print("  ⚠️  跳过：未安装 pdfplumber")
            return
        
        # 创建简单 PDF 进行测试（或使用 fixtures）
        # 这里我们测试错误处理
        with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as f:
            f.write(b"not a valid pdf content")
            temp_path = f.name
        
        try:
            result = parse_pdf(temp_path)
            
            # 无效PDF应该返回错误
            assert "error" in result, "无效PDF应返回错误"
            
            print("  ✅ PDF错误处理测试通过")
            self.passed += 1
        except AssertionError as e:
            print(f"  ❌ PDF错误处理测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ PDF错误处理测试异常: {e}")
            self.failed += 1
        finally:
            os.unlink(temp_path)
    
    def test_docx_parsing(self):
        """测试 DOCX 文件解析（依赖 python-docx）"""
        print("\n📘 测试 DOCX 文件解析...")
        
        # 检查依赖
        try:
            from docx import Document
        except ImportError:
            print("  ⚠️  跳过：未安装 python-docx")
            return
        
        # 创建测试 DOCX
        try:
            from docx import Document
            doc = Document()
            doc.add_paragraph("姓名：李四")
            doc.add_paragraph("电话：139-0000-0000")
            
            with tempfile.NamedTemporaryFile(suffix='.docx', delete=False) as f:
                temp_path = f.name
            
            doc.save(temp_path)
            
            result = parse_docx(temp_path)
            
            assert result.get("success") == True, "DOCX解析应成功"
            assert "李四" in result.get("text", ""), "应包含姓名"
            assert result.get("format") == "docx", "格式应为docx"
            
            print("  ✅ DOCX解析测试通过")
            self.passed += 1
            
        except Exception as e:
            print(f"  ❌ DOCX解析测试失败: {e}")
            self.failed += 1
        finally:
            if os.path.exists(temp_path):
                os.unlink(temp_path)
    
    def test_encoding_detection(self):
        """测试编码自动检测"""
        print("\n🔤 测试编码自动检测...")
        
        # 测试 GBK 编码
        with tempfile.NamedTemporaryFile(mode='wb', suffix='.txt', delete=False) as f:
            f.write("姓名：王五\n".encode('gbk'))
            temp_path = f.name
        
        try:
            result = parse_txt(temp_path)
            
            assert result.get("success") == True, "GBK文件应解析成功"
            assert "王五" in result.get("text", ""), "应包含正确内容"
            
            print("  ✅ 编码检测测试通过")
            self.passed += 1
        except AssertionError as e:
            print(f"  ❌ 编码检测测试失败: {e}")
            self.failed += 1
        except Exception as e:
            print(f"  ❌ 编码检测测试异常: {e}")
            self.failed += 1
        finally:
            os.unlink(temp_path)
    
    def run_all_tests(self):
        """运行所有测试"""
        print("=" * 60)
        print("🧪 简历解析脚本测试")
        print("=" * 60)
        
        self.test_txt_parsing()
        self.test_file_not_found()
        self.test_empty_txt()
        self.test_pdf_parsing()
        self.test_docx_parsing()
        self.test_encoding_detection()
        
        print("\n" + "=" * 60)
        print(f"📊 测试结果: 通过 {self.passed} / 失败 {self.failed}")
        print("=" * 60)
        
        return self.failed == 0


if __name__ == "__main__":
    tester = TestParseResume()
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)
