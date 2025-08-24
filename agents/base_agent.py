from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import json
import time

class BaseAgent(ABC):
    """基础智能体类"""
    
    def __init__(self, name: str, model, description: str = ""):
        self.name = name
        self.model = model
        self.description = description
        self.conversation_history = []
        
    @abstractmethod
    async def process(self, input_data: Any, **kwargs) -> Dict[str, Any]:
        """处理输入数据的方法，需要子类实现"""
        pass
    
    def add_to_history(self, role: str, content: str):
        """添加对话历史"""
        self.conversation_history.append({
            "role": role,
            "content": content,
            "timestamp": time.time()
        })
    
    def get_history(self) -> list:
        """获取对话历史"""
        return self.conversation_history.copy()
    
    def clear_history(self):
        """清空对话历史"""
        self.conversation_history.clear()
    
    def get_agent_info(self) -> Dict[str, Any]:
        """获取智能体信息"""
        return {
            "name": self.name,
            "description": self.description,
            "model": self.model.get_model_info() if self.model else None
        }
