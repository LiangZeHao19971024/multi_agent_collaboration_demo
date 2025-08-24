# 🚀 快速启动指南

## 📋 系统要求

- Windows 10/11
- Python 3.8+
- 网络连接

## ⚡ 5分钟快速开始

### 1. 安装依赖
```bash
# 双击运行 run.bat，选择选项1
# 或者在命令行中运行：
pip install -r requirements.txt
```

### 2. 配置API密钥（可选）
创建 `.env` 文件：
```env
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
GOOGLE_API_KEY=your_key_here
```

### 3. 运行演示
```bash
# 双击运行 run.bat，选择选项2
# 或者在命令行中运行：
python run_demo.py
```

### 4. 启动Web界面
```bash
# 双击运行 run.bat，选择选项4
# 或者在命令行中运行：
streamlit run app.py
```

## 🎯 核心功能演示

### 模型对比
- 支持8个主流大模型
- 自动性能评估
- 详细对比报告

### 智能体系统
- **研究智能体**: 数据分析
- **表格生成智能体**: 数据整理
- **评估智能体**: 性能评估

### 任务类型
- 数据分析
- 表格生成
- 模型评估

## 📊 输出结果

运行完成后，您将获得：
- `model_comparison_results.csv`: 对比结果
- `detailed_results.json`: 详细数据
- `comparison_table.md`: 对比表格

## 🔧 故障排除

### 常见问题

**Q: 提示"模块导入失败"**
A: 请先安装依赖包：`pip install -r requirements.txt`

**Q: API调用失败**
A: 检查API密钥配置和网络连接

**Q: 运行缓慢**
A: 这是正常现象，模型调用需要时间

### 获取帮助
- 查看 `README.md` 获取详细文档
- 运行 `python test_system.py` 检查系统状态
- 查看生成的日志文件

## 🎉 恭喜！

您已成功运行多智能体模型对比系统！

现在可以：
- 尝试不同的数据类型
- 测试不同的模型组合
- 分析对比结果
- 优化系统配置

---

**提示**: 首次运行建议先使用演示模式熟悉系统功能。
