#!/bin/bash
# 运行所有测试脚本

echo "========================================"
echo "🧪 简历优化技能测试套件"
echo "========================================"
echo ""

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# 检查 Python
echo "🔍 检查 Python 环境..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 Python3"
    exit 1
fi

echo "✅ Python 版本: $(python3 --version)"
echo ""

# 检查依赖
echo "📦 检查依赖..."
MISSING_DEPS=()

python3 -c "import pdfplumber" 2>/dev/null || MISSING_DEPS+=("pdfplumber>=0.10.0")
python3 -c "import docx" 2>/dev/null || MISSING_DEPS+=("python-docx>=1.1.0")

if [ ${#MISSING_DEPS[@]} -ne 0 ]; then
    echo "⚠️  缺少依赖：${MISSING_DEPS[*]}"
    echo "   尝试自动安装（python3 -m pip）..."
    python3 -m pip install "${MISSING_DEPS[@]}" \
        || echo "   ⚠️ 自动安装失败，请先手动运行：python3 -m pip install -r requirements.txt（仍将继续尝试运行测试）"
else
    echo "✅ 所有依赖已安装"
fi
echo ""

# 运行测试
TESTS_PASSED=0
TESTS_FAILED=0

echo "========================================"
echo "开始运行测试..."
echo "========================================"
echo ""

# 测试1: 简历解析
echo "📝 测试1: 简历解析脚本"
python3 test_parse_resume.py
if [ $? -eq 0 ]; then
    TESTS_PASSED=$((TESTS_PASSED + 1))
else
    TESTS_FAILED=$((TESTS_FAILED + 1))
fi
echo ""

# 测试2: 报告生成
echo "📝 测试2: 报告生成脚本"
python3 test_generate_report.py
if [ $? -eq 0 ]; then
    TESTS_PASSED=$((TESTS_PASSED + 1))
else
    TESTS_FAILED=$((TESTS_FAILED + 1))
fi
echo ""

# 测试3: 集成测试
echo "📝 测试3: 集成测试"
python3 test_integration.py
if [ $? -eq 0 ]; then
    TESTS_PASSED=$((TESTS_PASSED + 1))
else
    TESTS_FAILED=$((TESTS_FAILED + 1))
fi
echo ""

# 测试摘要
echo "========================================"
echo "📊 测试摘要"
echo "========================================"
echo "测试通过: $TESTS_PASSED"
echo "测试失败: $TESTS_FAILED"
echo ""

if [ $TESTS_FAILED -eq 0 ]; then
    echo "✅ 所有测试通过！"
    echo ""
    echo "Skill 可以正常交付。"
    exit 0
else
    echo "❌ 有测试失败，请检查问题。"
    exit 1
fi
