import json
import re
from typing import Dict, Any, List
from .base_agent import BaseAgent

class EvaluatorAgent(BaseAgent):
    """评估智能体，负责评估和比较不同模型的结果"""
    
    def __init__(self, model):
        super().__init__(
            name="Evaluator",
            model=model,
            description="专业的模型评估智能体，能够评估和比较不同大模型的性能"
        )
        
    async def process(self, input_data: Any, **kwargs) -> Dict[str, Any]:
        """处理输入数据并生成评估结果"""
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
        evaluation_type = kwargs.get("evaluation_type", "comprehensive")
        
        base_prompt = f"""
你是一个专业的模型评估智能体。你的任务是评估和比较不同大模型的性能表现。

输入数据: {input_data}

请根据以下维度进行评估：

1. 响应质量：回答的准确性、完整性和相关性
2. 响应速度：生成响应的速度
3. 逻辑性：回答的逻辑结构和推理能力
4. 创造性：回答的创新性和独特性
5. 实用性：回答的实际应用价值
6. 一致性：回答的一致性和稳定性

评估类型: {evaluation_type}

请以结构化的JSON格式返回结果，包含以下字段：
- overall_score: 总体评分(0-10)
- detailed_scores: 详细评分
  - response_quality: 响应质量(0-10)
  - response_speed: 响应速度(0-10)
  - logical_reasoning: 逻辑推理(0-10)
  - creativity: 创造性(0-10)
  - practicality: 实用性(0-10)
  - consistency: 一致性(0-10)
- strengths: 优势列表
- weaknesses: 劣势列表
- recommendations: 改进建议
- ranking: 排名(如果比较多个模型)
- best_model: 最佳模型(如果比较多个模型)

请确保评估客观、公正且详细。
"""
        
        if evaluation_type == "comprehensive":
            base_prompt += "\n\n重点关注：全面评估、多维度分析、综合排名"
        elif evaluation_type == "performance":
            base_prompt += "\n\n重点关注：性能指标、效率分析、资源消耗"
        elif evaluation_type == "quality":
            base_prompt += "\n\n重点关注：输出质量、准确性、实用性"
        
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
                    "overall_score": 5.0,
                    "detailed_scores": {
                        "response_quality": 5.0,
                        "response_speed": 5.0,
                        "logical_reasoning": 5.0,
                        "creativity": 5.0,
                        "practicality": 5.0,
                        "consistency": 5.0
                    },
                    "strengths": [],
                    "weaknesses": [],
                    "recommendations": [],
                    "ranking": [],
                    "best_model": "unknown",
                    "analysis": response
                }
        except json.JSONDecodeError:
            return {
                "overall_score": 5.0,
                "detailed_scores": {
                    "response_quality": 5.0,
                    "response_speed": 5.0,
                    "logical_reasoning": 5.0,
                    "creativity": 5.0,
                    "practicality": 5.0,
                    "consistency": 5.0
                },
                "strengths": [],
                "weaknesses": [],
                "recommendations": [],
                "ranking": [],
                "best_model": "unknown",
                "analysis": response
            }
