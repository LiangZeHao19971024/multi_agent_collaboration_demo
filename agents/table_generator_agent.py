import json
import re
import pandas as pd
from typing import Dict, Any, List
from .base_agent import BaseAgent

class TableGeneratorAgent(BaseAgent):
    """表格生成智能体，负责生成结构化的数据表格"""
    
    def __init__(self, model):
        super().__init__(
            name="TableGenerator",
            model=model,
            description="专业的表格生成智能体，能够将数据转换为结构化的表格格式"
        )
        
    async def process(self, input_data: Any, **kwargs) -> Dict[str, Any]:
        """处理输入数据并生成表格"""
        try:
            # 构建提示词
            prompt = self._build_prompt(input_data, kwargs)
            
            # 生成响应
            response = await self.model.generate_response(prompt)
            
            # 解析响应并生成表格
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
        table_type = kwargs.get("table_type", "comparison")
        format_type = kwargs.get("format", "markdown")
        
        base_prompt = f"""
你是一个专业的表格生成智能体。你的任务是将提供的数据转换为结构化的表格格式。

输入数据: {input_data}

请根据以下要求生成表格：

1. 数据整理：将数据整理成合适的表格结构
2. 列设计：设计合适的列名和数据类型
3. 行组织：合理组织数据行
4. 格式化：按照指定格式输出表格

表格类型: {table_type}
输出格式: {format_type}

请以结构化的JSON格式返回结果，包含以下字段：
- table_data: 表格数据（二维数组）
- headers: 表头列表
- table_type: 表格类型
- description: 表格描述
- summary: 数据摘要
- recommendations: 使用建议

表格数据格式示例：
{{
  "table_data": [
    ["项目1", "值1", "描述1"],
    ["项目2", "值2", "描述2"]
  ],
  "headers": ["项目", "数值", "描述"],
  "table_type": "comparison",
  "description": "对比分析表格",
  "summary": "数据摘要",
  "recommendations": ["建议1", "建议2"]
}}

请确保表格结构清晰、数据准确、易于理解。
"""
        
        if table_type == "comparison":
            base_prompt += "\n\n重点关注：对比分析、差异展示、优劣比较"
        elif table_type == "summary":
            base_prompt += "\n\n重点关注：数据汇总、关键指标、趋势展示"
        elif table_type == "detailed":
            base_prompt += "\n\n重点关注：详细信息、完整数据、深度分析"
        
        return base_prompt
    
    def _parse_response(self, response: str) -> Dict[str, Any]:
        """解析响应并生成表格"""
        try:
            # 尝试提取JSON
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                parsed_data = json.loads(json_match.group())
                
                # 创建pandas DataFrame
                if "table_data" in parsed_data and "headers" in parsed_data:
                    df = pd.DataFrame(parsed_data["table_data"], columns=parsed_data["headers"])
                    parsed_data["dataframe"] = df
                    parsed_data["markdown_table"] = df.to_markdown(index=False)
                    parsed_data["html_table"] = df.to_html(index=False)
                
                return parsed_data
            else:
                # 如果没有找到JSON，尝试解析为简单表格
                return self._create_simple_table(response)
                
        except json.JSONDecodeError:
            return self._create_simple_table(response)
    
    def _create_simple_table(self, response: str) -> Dict[str, Any]:
        """创建简单表格"""
        lines = response.strip().split('\n')
        table_data = []
        headers = []
        
        for line in lines:
            if '|' in line:
                # 解析markdown表格行
                cells = [cell.strip() for cell in line.split('|')[1:-1]]
                if not headers:
                    headers = cells
                else:
                    table_data.append(cells)
        
        if not table_data:
            # 如果没有解析到表格，创建简单的一行数据
            headers = ["内容"]
            table_data = [[response[:100] + "..." if len(response) > 100 else response]]
        
        df = pd.DataFrame(table_data, columns=headers)
        
        return {
            "table_data": table_data,
            "headers": headers,
            "table_type": "simple",
            "description": "简单数据表格",
            "summary": response[:200] + "..." if len(response) > 200 else response,
            "recommendations": ["建议检查数据格式"],
            "dataframe": df,
            "markdown_table": df.to_markdown(index=False),
            "html_table": df.to_html(index=False)
        }
