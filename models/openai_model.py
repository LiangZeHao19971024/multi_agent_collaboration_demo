import asyncio
from typing import Dict, Any
from openai import AsyncOpenAI
from .base_model import BaseModel
from config import Config

class OpenAIModel(BaseModel):
    """OpenAI模型实现类"""
    
    def __init__(self, model_name: str, config: Dict[str, Any]):
        super().__init__(model_name, "openai", config)
        self.client = AsyncOpenAI(
            api_key=Config.OPENAI_API_KEY,
            base_url=Config.OPENAI_BASE_URL
        )
    
    async def generate_response(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """生成OpenAI响应"""
        try:
            start_time = time.time()
            
            response = await self.client.chat.completions.create(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}],
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                **kwargs
            )
            
            end_time = time.time()
            response_text = response.choices[0].message.content
            
            metadata = {
                "usage": {
                    "prompt_tokens": response.usage.prompt_tokens,
                    "completion_tokens": response.usage.completion_tokens,
                    "total_tokens": response.usage.total_tokens
                },
                "response_time": end_time - start_time,
                "finish_reason": response.choices[0].finish_reason
            }
            
            return self.format_response(response_text, metadata)
            
        except Exception as e:
            return self.format_response(
                f"错误: {str(e)}", 
                {"error": str(e), "response_time": 0}
            )

import time
