from typing import Dict, Any
from .openai_model import OpenAIModel
from .anthropic_model import AnthropicModel
from .google_model import GoogleModel
from config import Config

class ModelFactory:
    """模型工厂类，用于创建不同类型的模型实例"""
    
    @staticmethod
    def create_model(model_key: str, config: Dict[str, Any] = None) -> Any:
        """根据模型键创建对应的模型实例"""
        if model_key not in Config.MODELS:
            raise ValueError(f"不支持的模型: {model_key}")
        
        model_info = Config.MODELS[model_key]
        provider = model_info["provider"]
        model_name = model_info["model_name"]
        
        # 合并配置
        model_config = {
            "temperature": Config.TEMPERATURE,
            "max_tokens": Config.MAX_TOKENS
        }
        if config:
            model_config.update(config)
        
        # 根据提供商创建对应的模型实例
        if provider == "openai":
            return OpenAIModel(model_name, model_config)
        elif provider == "anthropic":
            return AnthropicModel(model_name, model_config)
        elif provider == "google":
            return GoogleModel(model_name, model_config)
        else:
            raise ValueError(f"不支持的提供商: {provider}")
    
    @staticmethod
    def get_available_models() -> Dict[str, Dict[str, Any]]:
        """获取所有可用的模型信息"""
        return Config.MODELS.copy()
    
    @staticmethod
    def get_models_by_provider(provider: str) -> Dict[str, Dict[str, Any]]:
        """根据提供商获取模型列表"""
        return {
            key: info for key, info in Config.MODELS.items() 
            if info["provider"] == provider
        }
