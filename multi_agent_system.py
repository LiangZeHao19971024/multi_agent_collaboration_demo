import asyncio
import json
from typing import Dict, Any, List, Optional
from models.model_factory import ModelFactory
from agents.researcher_agent import ResearcherAgent
from agents.table_generator_agent import TableGeneratorAgent
from agents.evaluator_agent import EvaluatorAgent

class MultiAgentSystem:
    """多智能体系统，负责协调不同智能体的工作"""
    
    def __init__(self):
        self.agents = {}
        self.models = {}
        self.results_history = []
        
    async def initialize_models(self, model_keys: List[str], config: Dict[str, Any] = None):
        """初始化模型"""
        for model_key in model_keys:
            try:
                model = ModelFactory.create_model(model_key, config)
                self.models[model_key] = model
                print(f"✅ 成功初始化模型: {model_key}")
            except Exception as e:
                print(f"❌ 初始化模型失败 {model_key}: {str(e)}")
    
    async def initialize_agents(self, model_key: str):
        """为指定模型初始化智能体"""
        if model_key not in self.models:
            raise ValueError(f"模型 {model_key} 未初始化")
        
        model = self.models[model_key]
        
        # 创建智能体
        self.agents[f"{model_key}_researcher"] = ResearcherAgent(model)
        self.agents[f"{model_key}_table_generator"] = TableGeneratorAgent(model)
        self.agents[f"{model_key}_evaluator"] = EvaluatorAgent(model)
        
        print(f"✅ 成功为模型 {model_key} 初始化智能体")
    
    def route_task(self, task: str, input_data: Any) -> str:
        """路由任务到合适的智能体"""
        task_lower = task.lower()
        
        # 研究分析任务
        if any(keyword in task_lower for keyword in ["分析", "研究", "理解", "洞察", "发现"]):
            return "researcher"
        
        # 表格生成任务
        elif any(keyword in task_lower for keyword in ["表格", "表", "数据整理", "结构化", "格式化"]):
            return "table_generator"
        
        # 评估任务
        elif any(keyword in task_lower for keyword in ["评估", "比较", "评分", "排名", "对比"]):
            return "evaluator"
        
        # 默认路由到研究智能体
        else:
            return "researcher"
    
    async def process_task(self, task: str, input_data: Any, model_key: str, **kwargs) -> Dict[str, Any]:
        """处理任务"""
        try:
            # 路由任务
            agent_type = self.route_task(task, input_data)
            agent_key = f"{model_key}_{agent_type}"
            
            if agent_key not in self.agents:
                await self.initialize_agents(model_key)
            
            agent = self.agents[agent_key]
            
            # 执行任务
            result = await agent.process(input_data, **kwargs)
            
            # 记录结果
            self.results_history.append({
                "task": task,
                "model": model_key,
                "agent": agent_type,
                "result": result,
                "timestamp": asyncio.get_event_loop().time()
            })
            
            return result
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "model": model_key,
                "task": task
            }
    
    async def compare_models(self, task: str, input_data: Any, model_keys: List[str], **kwargs) -> Dict[str, Any]:
        """比较多个模型的性能"""
        results = {}
        
        for model_key in model_keys:
            print(f"🔄 正在使用模型 {model_key} 处理任务...")
            result = await self.process_task(task, input_data, model_key, **kwargs)
            results[model_key] = result
            
            # 添加延迟避免API限制
            await asyncio.sleep(1)
        
        # 使用评估智能体比较结果
        if len(model_keys) > 1:
            comparison_data = {
                "task": task,
                "input_data": input_data,
                "results": results
            }
            
            # 使用第一个模型作为评估模型
            evaluator_key = f"{model_keys[0]}_evaluator"
            if evaluator_key in self.agents:
                evaluation_result = await self.agents[evaluator_key].process(
                    comparison_data, 
                    evaluation_type="comprehensive"
                )
                results["evaluation"] = evaluation_result
        
        return results
    
    def get_results_summary(self) -> Dict[str, Any]:
        """获取结果摘要"""
        if not self.results_history:
            return {"message": "暂无结果"}
        
        summary = {
            "total_tasks": len(self.results_history),
            "models_used": list(set(r["model"] for r in self.results_history)),
            "agents_used": list(set(r["agent"] for r in self.results_history)),
            "success_rate": len([r for r in self.results_history if r["result"].get("success", False)]) / len(self.results_history),
            "recent_results": self.results_history[-5:]  # 最近5个结果
        }
        
        return summary
    
    def export_results(self, filename: str = "results.json"):
        """导出结果到文件"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.results_history, f, ensure_ascii=False, indent=2)
        print(f"✅ 结果已导出到 {filename}")
    
    def clear_history(self):
        """清空历史记录"""
        self.results_history.clear()
        for agent in self.agents.values():
            agent.clear_history()
