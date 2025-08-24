import asyncio
import json
import pandas as pd
from typing import Dict, Any, List
from multi_agent_system import MultiAgentSystem
from data_generator import DataGenerator
from models.model_factory import ModelFactory

class ModelComparisonRunner:
    """模型对比运行器"""
    
    def __init__(self):
        self.system = MultiAgentSystem()
        self.results = {}
        
    async def run_comparison(self, model_keys: List[str], tasks: List[Dict[str, Any]]):
        """运行模型对比"""
        print("🚀 开始多智能体模型对比实验...")
        print(f"📊 参与模型: {', '.join(model_keys)}")
        print(f"📝 任务数量: {len(tasks)}")
        print("-" * 50)
        
        # 初始化模型
        await self.system.initialize_models(model_keys)
        
        # 运行任务
        for i, task in enumerate(tasks, 1):
            print(f"\n📋 任务 {i}/{len(tasks)}: {task['name']}")
            print(f"📄 任务描述: {task['description']}")
            
            # 比较模型性能
            results = await self.system.compare_models(
                task['task'],
                task['data'],
                model_keys,
                **task.get('kwargs', {})
            )
            
            self.results[task['name']] = results
            
            print(f"✅ 任务 {i} 完成")
            print("-" * 30)
        
        # 生成总结报告
        await self.generate_summary_report(model_keys)
        
        return self.results
    
    async def generate_summary_report(self, model_keys: List[str]):
        """生成总结报告"""
        print("\n📊 生成总结报告...")
        
        # 收集所有结果
        all_results = []
        for task_name, task_results in self.results.items():
            for model_key, result in task_results.items():
                if model_key != "evaluation" and result.get("success"):
                    all_results.append({
                        "task": task_name,
                        "model": model_key,
                        "response_time": result.get("raw_response", {}).get("metadata", {}).get("response_time", 0),
                        "success": result.get("success", False),
                        "response_length": len(result.get("raw_response", {}).get("response", ""))
                    })
        
        # 创建结果表格
        if all_results:
            df = pd.DataFrame(all_results)
            
            # 计算统计信息
            summary_stats = df.groupby('model').agg({
                'response_time': ['mean', 'std'],
                'success': 'mean',
                'response_length': ['mean', 'std']
            }).round(3)
            
            print("\n📈 模型性能统计:")
            print(summary_stats)
            
            # 保存结果
            df.to_csv('model_comparison_results.csv', index=False, encoding='utf-8')
            self.system.export_results('detailed_results.json')
            
            print("\n✅ 结果已保存到文件:")
            print("  - model_comparison_results.csv")
            print("  - detailed_results.json")
    
    def create_comparison_table(self) -> str:
        """创建对比表格"""
        if not self.results:
            return "暂无结果"
        
        # 收集数据
        table_data = []
        headers = ["任务", "模型", "响应时间(秒)", "成功率", "响应长度", "状态"]
        
        for task_name, task_results in self.results.items():
            for model_key, result in task_results.items():
                if model_key != "evaluation":
                    metadata = result.get("raw_response", {}).get("metadata", {})
                    table_data.append([
                        task_name,
                        model_key,
                        f"{metadata.get('response_time', 0):.3f}",
                        "✅" if result.get("success") else "❌",
                        len(result.get("raw_response", {}).get("response", "")),
                        "成功" if result.get("success") else "失败"
                    ])
        
        # 创建DataFrame并转换为markdown
        df = pd.DataFrame(table_data, columns=headers)
        return df.to_markdown(index=False)

async def main():
    """主函数"""
    print("🤖 多智能体模型对比系统")
    print("=" * 50)
    
    # 定义要测试的模型（排除GPT-4o作为基准）
    model_keys = [
        "gpt-4o-mini",
        "gpt-3.5-turbo", 
        "claude-3-opus",
        "claude-3-sonnet",
        "claude-3-haiku",
        "gemini-pro",
        "gemini-flash"
    ]
    
    # 定义测试任务
    tasks = [
        {
            "name": "公司数据分析",
            "description": "分析中国互联网公司数据，识别关键趋势",
            "task": "请分析这些公司数据，识别关键趋势和洞察",
            "data": DataGenerator.generate_company_data(),
            "kwargs": {"task_type": "data_analysis"}
        },
        {
            "name": "AI模型对比表格",
            "description": "生成AI模型对比的表格",
            "task": "请将这些AI模型数据整理成对比表格",
            "data": DataGenerator.generate_ai_model_comparison(),
            "kwargs": {"table_type": "comparison"}
        },
        {
            "name": "学生成绩分析",
            "description": "分析学生成绩数据，提供教育建议",
            "task": "请分析这些学生成绩数据，提供教育改进建议",
            "data": DataGenerator.generate_student_performance(),
            "kwargs": {"task_type": "data_analysis"}
        },
        {
            "name": "销售数据表格",
            "description": "将销售数据整理成表格格式",
            "task": "请将这些销售数据整理成结构化的表格",
            "data": DataGenerator.generate_sales_data(),
            "kwargs": {"table_type": "summary"}
        },
        {
            "name": "研究主题分析",
            "description": "分析研究主题并提供研究建议",
            "task": "请分析这个研究主题，提供研究方向和方法的建议",
            "data": DataGenerator.generate_research_topic(),
            "kwargs": {"task_type": "prediction"}
        }
    ]
    
    # 创建运行器并执行对比
    runner = ModelComparisonRunner()
    results = await runner.run_comparison(model_keys, tasks)
    
    # 生成对比表格
    print("\n📋 模型对比结果表格:")
    print("=" * 80)
    comparison_table = runner.create_comparison_table()
    print(comparison_table)
    
    # 保存表格到文件
    with open('comparison_table.md', 'w', encoding='utf-8') as f:
        f.write("# 多智能体模型对比结果\n\n")
        f.write(comparison_table)
    
    print(f"\n✅ 对比表格已保存到 comparison_table.md")
    
    # 显示系统摘要
    summary = runner.system.get_results_summary()
    print(f"\n📊 系统运行摘要:")
    print(f"  总任务数: {summary['total_tasks']}")
    print(f"  使用模型: {', '.join(summary['models_used'])}")
    print(f"  成功率: {summary['success_rate']:.2%}")
    
    print("\n🎉 实验完成！")

if __name__ == "__main__":
    # 运行主程序
    asyncio.run(main())
