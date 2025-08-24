from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import json
import time

class BaseModel(ABC):
    """基础模型类，定义所有模型的通用接口"""
    
    def __init__(self, model_name: str, provider: str, config: Dict[str, Any]):
        self.model_name = model_name
        self.provider = provider
        self.config = config
        self.temperature = config.get("temperature", 0.7)
        self.max_tokens = config.get("max_tokens", 2000)
        
    @abstractmethod
    async def generate_response(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """生成响应的方法，需要子类实现"""
        pass
    
    def format_response(self, response: str, metadata: Dict[str, Any]) -> Dict[str, Any]:
        """格式化响应结果"""
        return {
            "model": self.model_name,
            "provider": self.provider,
            "response": response,
            "metadata": metadata,
            "timestamp": time.time()
        }
    
    def validate_response(self, response: str) -> bool:
        """验证响应是否有效"""
        return response is not None and len(response.strip()) > 0
    
    def get_model_info(self) -> Dict[str, Any]:
        """获取模型信息"""
        return {
            "model_name": self.model_name,
            "provider": self.provider,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens
        }
