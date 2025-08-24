import asyncio
import time
from typing import Dict, Any
import anthropic
from .base_model import BaseModel
from config import Config

class AnthropicModel(BaseModel):
    """Anthropic模型实现类"""
    
    def __init__(self, model_name: str, config: Dict[str, Any]):
        super().__init__(model_name, "anthropic", config)
        self.client = anthropic.AsyncAnthropic(api_key=Config.ANTHROPIC_API_KEY)
    
    async def generate_response(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """生成Anthropic响应"""
        try:
            start_time = time.time()
            
            response = await self.client.messages.create(
                model=self.model_name,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                messages=[{"role": "user", "content": prompt}],
                **kwargs
            )
            
            end_time = time.time()
            response_text = response.content[0].text
            
            metadata = {
                "usage": {
                    "input_tokens": response.usage.input_tokens,
                    "output_tokens": response.usage.output_tokens
                },
                "response_time": end_time - start_time,
                "stop_reason": response.stop_reason
            }
            
            return self.format_response(response_text, metadata)
            
        except Exception as e:
            return self.format_response(
                f"错误: {str(e)}", 
                {"error": str(e), "response_time": 0}
            )
