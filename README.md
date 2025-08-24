# 🤖 多智能体模型对比系统

一个用于对比不同大语言模型性能的多智能体系统，支持OpenAI、Anthropic、Google三大厂商的主流模型。

## 🎯 项目目标

- **模型对比**: 对比GPT-4o之下最好的大模型
- **智能体替换**: 将Chart Generator替换为Table Generator
- **提示词优化**: 优化Researcher智能体提示词和路由逻辑
- **性能评估**: 生成详细的对比表格和评估报告

## 🚀 功能特性

### 📊 支持的模型
- **OpenAI**: GPT-4o, GPT-4o-mini, GPT-3.5-turbo
- **Anthropic**: Claude-3-Opus, Claude-3-Sonnet, Claude-3-Haiku
- **Google**: Gemini Pro, Gemini 1.5 Flash

### 🤖 智能体系统
- **研究智能体 (Researcher)**: 数据分析和洞察生成
- **表格生成智能体 (TableGenerator)**: 结构化数据整理和表格生成
- **评估智能体 (Evaluator)**: 模型性能评估和对比分析

### 📈 评估维度
- 响应质量 (0-10)
- 响应速度 (0-10)
- 逻辑推理 (0-10)
- 创造性 (0-10)
- 实用性 (0-10)
- 一致性 (0-10)

## 🛠️ 安装和配置

### 1. 环境要求
- Python 3.8+
- Windows 10/11

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 配置API密钥
创建 `.env` 文件并配置以下API密钥：

```env
# OpenAI API Keys
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1

# Anthropic API Keys
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Google AI API Keys
GOOGLE_API_KEY=your_google_api_key_here

# 其他配置
MODEL_TEMPERATURE=0.7
MAX_TOKENS=2000
```

## 🎮 使用方法

### 命令行运行
```bash
# 运行完整的模型对比实验
python main.py

# 运行Web界面
streamlit run app.py
```

### Web界面使用
1. 启动Web应用：`streamlit run app.py`
2. 在浏览器中打开 http://localhost:8501
3. 选择要测试的模型和数据类型
4. 配置任务参数
5. 运行实验并查看结果

## 📁 项目结构

```
10/
├── models/                 # 模型实现
│   ├── __init__.py
│   ├── base_model.py      # 基础模型类
│   ├── openai_model.py    # OpenAI模型实现
│   ├── anthropic_model.py # Anthropic模型实现
│   ├── google_model.py    # Google模型实现
│   └── model_factory.py   # 模型工厂
├── agents/                # 智能体实现
│   ├── __init__.py
│   ├── base_agent.py      # 基础智能体类
│   ├── researcher_agent.py # 研究智能体
│   ├── table_generator_agent.py # 表格生成智能体
│   └── evaluator_agent.py # 评估智能体
├── multi_agent_system.py  # 多智能体系统
├── data_generator.py      # 数据生成器
├── main.py               # 主程序
├── app.py                # Streamlit Web应用
├── config.py             # 配置文件
├── requirements.txt      # 依赖包
└── README.md            # 项目文档
```

## 🔬 实验设计

### 测试任务
1. **公司数据分析**: 分析中国互联网公司数据
2. **AI模型对比表格**: 生成AI模型对比表格
3. **学生成绩分析**: 分析学生成绩数据
4. **销售数据表格**: 整理销售数据
5. **研究主题分析**: 分析研究主题

### 数据类型
- 公司数据
- AI模型对比数据
- 学生成绩数据
- 销售数据
- 研究主题

## 📊 输出结果

### 生成文件
- `model_comparison_results.csv`: 模型对比结果
- `detailed_results.json`: 详细结果数据
- `comparison_table.md`: 对比表格

### 评估指标
- 总体评分
- 详细评分 (6个维度)
- 优势分析
- 劣势分析
- 改进建议
- 模型排名

## 🎯 核心优化

### 1. 智能体替换
- 将Chart Generator替换为Table Generator
- 专注于结构化数据整理和表格生成
- 支持多种表格格式 (Markdown, HTML, CSV)

### 2. 提示词优化
- 优化Researcher智能体提示词
- 改进任务路由逻辑
- 提升分析准确性和深度

### 3. 路由逻辑优化
- 基于关键词的智能任务分发
- 自动选择最合适的智能体
- 提升处理效率和成功率

## 🔧 自定义配置

### 模型配置
在 `config.py` 中修改模型配置：

```python
MODELS = {
    "your_model": {
        "provider": "your_provider",
        "model_name": "your_model_name",
        "description": "模型描述"
    }
}
```

### 智能体配置
可以添加新的智能体类型：

```python
class YourAgent(BaseAgent):
    def __init__(self, model):
        super().__init__("YourAgent", model, "描述")
    
    async def process(self, input_data, **kwargs):
        # 实现处理逻辑
        pass
```

## 📈 性能优化

### 异步处理
- 使用asyncio进行异步模型调用
- 并行处理多个模型请求
- 提升整体处理速度

### 错误处理
- 完善的异常处理机制
- 自动重试机制
- 详细的错误日志

### 资源管理
- 智能的API调用频率控制
- 内存使用优化
- 结果缓存机制

## 🤝 贡献指南

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 📞 联系方式

如有问题或建议，请通过以下方式联系：
- 提交 Issue
- 发送邮件
- 创建 Pull Request

## 🙏 致谢

感谢以下开源项目和技术：
- OpenAI API
- Anthropic API
- Google AI API
- Streamlit
- Pandas
- Plotly

---

**注意**: 使用前请确保已配置有效的API密钥，并遵守各厂商的使用条款和限制。
