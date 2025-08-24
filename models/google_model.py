import asyncio
import time
from typing import Dict, Any
import google.generativeai as genai
from .base_model import BaseModel
from config import Config

class GoogleModel(BaseModel):
    """Google模型实现类"""
    
    def __init__(self, model_name: str, config: Dict[str, Any]):
        super().__init__(model_name, "google", config)
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel(model_name)
    
    async def generate_response(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """生成Google响应"""
        try:
            start_time = time.time()
            
            # Google AI是同步的，所以我们需要在线程池中运行
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                None, 
                lambda: self.model.generate_content(
                    prompt,
                    generation_config=genai.types.GenerationConfig(
                        temperature=self.temperature,
                        max_output_tokens=self.max_tokens,
                        **kwargs
                    )
                )
            )
            
            end_time = time.time()
            response_text = response.text
            
            metadata = {
                "usage": {
                    "prompt_token_count": getattr(response, 'prompt_token_count', 0),
                    "candidates_token_count": getattr(response, 'candidates_token_count', 0)
                },
                "response_time": end_time - start_time,
                "finish_reason": getattr(response, 'finish_reason', 'unknown')
            }
            
            return self.format_response(response_text, metadata)
            
        except Exception as e:
            return self.format_response(
                f"错误: {str(e)}", 
                {"error": str(e), "response_time": 0}
            )
