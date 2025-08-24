import json
import re
from typing import Dict, Any, List
from .base_agent import BaseAgent

class ResearcherAgent(BaseAgent):
    """研究智能体，负责数据分析和处理"""
    
    def __init__(self, model):
        super().__init__(
            name="Researcher",
            model=model,
            description="专业的数据研究分析智能体，能够分析数据、生成见解和提供建议"
        )
        
    async def process(self, input_data: Any, **kwargs) -> Dict[str, Any]:
        """处理输入数据"""
        try:
            # 构建提示词
            prompt = self._build_prompt(input_data, kwargs)
            
            # 生成响应
            response = await self.model.generate_response(prompt)
            
            # 解析响应
            result = self._parse_response(response["response"])
            
            # 添加到历史
            self.add_to_history("user", str(input_data))
            self.add_to_history("assistant", response["response"])
            
            return {
                "success": True,
                "data": result,
                "raw_response": response,
                "agent": self.name
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "agent": self.name
            }
    
    def _build_prompt(self, input_data: Any, kwargs: Dict[str, Any]) -> str:
        """构建提示词"""
        task_type = kwargs.get("task_type", "general_analysis")
        
        base_prompt = f"""
你是一个专业的数据研究分析智能体。你的任务是分析提供的数据并生成有价值的见解。

输入数据: {input_data}

请根据以下要求进行分析：

1. 数据理解：理解数据的结构和内容
2. 关键发现：识别数据中的关键模式和趋势
3. 洞察分析：提供深入的数据洞察
4. 建议：基于分析结果提供建议
5. 可视化建议：建议合适的图表类型来展示数据

请以结构化的JSON格式返回结果，包含以下字段：
- summary: 数据摘要
- key_findings: 关键发现列表
- insights: 洞察分析
- recommendations: 建议列表
- visualization_suggestions: 可视化建议
- data_quality: 数据质量评估
- confidence_score: 分析置信度(0-1)

请确保分析准确、客观且有用。
"""
        
        if task_type == "data_analysis":
            base_prompt += "\n\n重点关注：数据趋势、异常值、相关性分析"
        elif task_type == "comparison":
            base_prompt += "\n\n重点关注：对比分析、差异识别、优劣评估"
        elif task_type == "prediction":
            base_prompt += "\n\n重点关注：趋势预测、风险评估、未来展望"
        
        return base_prompt
    
    def _parse_response(self, response: str) -> Dict[str, Any]:
        """解析响应"""
        try:
            # 尝试提取JSON
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            else:
                # 如果没有找到JSON，返回原始响应
                return {
                    "summary": response[:200] + "..." if len(response) > 200 else response,
                    "key_findings": [],
                    "insights": response,
                    "recommendations": [],
                    "visualization_suggestions": [],
                    "data_quality": "unknown",
                    "confidence_score": 0.5
                }
        except json.JSONDecodeError:
            return {
                "summary": response[:200] + "..." if len(response) > 200 else response,
                "key_findings": [],
                "insights": response,
                "recommendations": [],
                "visualization_suggestions": [],
                "data_quality": "unknown",
                "confidence_score": 0.5
            }
