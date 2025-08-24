import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class Config:
    """配置类，包含所有API密钥和模型设置"""
    
    # OpenAI配置
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    
    # Anthropic配置
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
    
    # Google AI配置
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
    
    # 模型参数
    TEMPERATURE = float(os.getenv("MODEL_TEMPERATURE", "0.7"))
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", "2000"))
    
    # 支持的模型列表
    MODELS = {
        "gpt-4o": {
            "provider": "openai",
            "model_name": "gpt-4o",
            "description": "OpenAI GPT-4 Omni"
        },
        "gpt-4o-mini": {
            "provider": "openai", 
            "model_name": "gpt-4o-mini",
            "description": "OpenAI GPT-4 Omni Mini"
        },
        "gpt-3.5-turbo": {
            "provider": "openai",
            "model_name": "gpt-3.5-turbo", 
            "description": "OpenAI GPT-3.5 Turbo"
        },
        "claude-3-opus": {
            "provider": "anthropic",
            "model_name": "claude-3-opus-20240229",
            "description": "Anthropic Claude 3 Opus"
        },
        "claude-3-sonnet": {
            "provider": "anthropic",
            "model_name": "claude-3-sonnet-20240229",
            "description": "Anthropic Claude 3 Sonnet"
        },
        "claude-3-haiku": {
            "provider": "anthropic", 
            "model_name": "claude-3-haiku-20240307",
            "description": "Anthropic Claude 3 Haiku"
        },
        "gemini-pro": {
            "provider": "google",
            "model_name": "gemini-pro",
            "description": "Google Gemini Pro"
        },
        "gemini-flash": {
            "provider": "google",
            "model_name": "gemini-1.5-flash",
            "description": "Google Gemini 1.5 Flash"
        }
    }
