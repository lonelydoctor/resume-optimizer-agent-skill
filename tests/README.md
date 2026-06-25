# 简历诊断技能测试集

## 重要提示

**HTML 可视化诊断报告是 Skill 的【必备输出】，不可省略！**

每次运行必须同时输出：
1. ✅ 对话区诊断分析报告（自然语言）
2. ✅ **HTML 可视化诊断报告**（包含雷达图、评分卡片等）【必备】
3. ✅ 优化后的简历文件（纯简历内容）

## 测试结构

```
tests/
├── test_parse_resume.py           # 简历解析脚本测试
├── test_generate_report.py        # 可视化报告生成测试【必备输出验证】
├── test_integration.py            # 集成测试【三输出验证】
├── fixtures/
│   ├── sample_resume.txt          # 样本简历文本
│   ├── sample_diagnosis.json      # 样本诊断数据
│   └── sample_resume_cn.txt       # 中文样本简历
└── README.md                      # 测试说明
```

## 运行测试

```bash
# 安装依赖
cd tests
python3 -m pip install "pdfplumber>=0.10.0" "python-docx>=1.1.0"

# 运行所有测试
python test_parse_resume.py
python test_generate_report.py       # 包含【必备输出验证】
python test_integration.py           # 包含【三输出验证】

# 或使用一键脚本
bash run_all_tests.sh

# 或使用 pytest
pytest tests/
```

## 测试覆盖

### parse_resume.py
- [x] TXT 文件解析
- [x] PDF 文件解析
- [x] DOCX 文件解析
- [x] 文件不存在处理
- [x] 空文件处理
- [x] 文件过大处理
- [x] 不支持的格式处理

### generate_visual_report.py【必备输出】
- [x] HTML 报告生成
- [x] 六维度雷达图生成（SVG）
- [x] 评分卡片显示
- [x] 问题分级统计
- [x] ATS 关键词分析
- [x] 【必备输出验证】所有必备元素检查
- [x] 数据缺失处理
- [x] 无效 JSON 处理
- [x] 文件写入权限处理

### 集成测试【三输出验证】
- [x] 完整流程测试（解析 → 诊断 → HTML报告 + 优化简历）
- [x] 验证三输出：对话区报告 + HTML报告 + 优化简历

## 预期输出

所有测试应返回：
```
⚠️  重要提示：HTML可视化报告是 Skill 的【必备输出】
    不可跳过或省略！

✅ 测试通过: test_xxx
...

================
测试完成: 通过 X / 失败 Y
================
```

## HTML报告必备元素检查清单

- [ ] 六维度雷达图（SVG格式）
- [ ] 总体评分卡片（分数+等级）
- [ ] 问题分级统计（P0/P1/P2）
- [ ] ATS关键词分析（如有JD）
- [ ] 优势亮点展示
- [ ] 快速改进建议
- [ ] 响应式布局
- [ ] 内嵌CSS样式（独立可读）
