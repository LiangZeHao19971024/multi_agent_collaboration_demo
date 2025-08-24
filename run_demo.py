#!/usr/bin/env python3
"""
演示脚本 - 快速测试多智能体模型对比系统
"""

import asyncio
import json
import os
from typing import Dict, Any, List
from multi_agent_system import MultiAgentSystem
from data_generator import DataGenerator
from models.model_factory import ModelFactory

class DemoRunner:
    """演示运行器"""
    
    def __init__(self):
        self.system = MultiAgentSystem()
        
    async def run_demo(self):
        """运行演示"""
        print("🎬 多智能体模型对比系统演示")
        print("=" * 50)
        
        # 检查API配置
        if not self.check_api_config():
            print("❌ 请先配置API密钥！")
            print("📝 请创建 .env 文件并配置以下API密钥：")
            print("   - OPENAI_API_KEY")
            print("   - ANTHROPIC_API_KEY") 
            print("   - GOOGLE_API_KEY")
            return
        
        # 选择演示模式
        print("\n🎯 选择演示模式:")
        print("1. 快速演示 (使用模拟数据)")
        print("2. 完整演示 (需要API密钥)")
        
        choice = input("请输入选择 (1/2): ").strip()
        
        if choice == "1":
            await self.quick_demo()
        elif choice == "2":
            await self.full_demo()
        else:
            print("❌ 无效选择")
    
    def check_api_config(self) -> bool:
        """检查API配置"""
        required_keys = ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY"]
        
        for key in required_keys:
            if not os.getenv(key):
                return False
        return True
    
    async def quick_demo(self):
        """快速演示"""
        print("\n🚀 开始快速演示...")
        
        # 生成演示数据
        demo_data = DataGenerator.generate_company_data()
        
        print(f"📊 演示数据: {demo_data['description']}")
        print(f"📄 数据条数: {len(demo_data['data'])}")
        
        # 模拟结果
        mock_results = {
            "gpt-4o-mini": {
                "success": True,
                "raw_response": {
                    "response": "这是一个模拟的GPT-4o-mini响应，展示了数据分析能力...",
                    "metadata": {"response_time": 1.2}
                }
            },
            "claude-3-sonnet": {
                "success": True,
                "raw_response": {
                    "response": "这是一个模拟的Claude-3-Sonnet响应，展示了推理能力...",
                    "metadata": {"response_time": 1.5}
                }
            },
            "gemini-pro": {
                "success": True,
                "raw_response": {
                    "response": "这是一个模拟的Gemini Pro响应，展示了创造性...",
                    "metadata": {"response_time": 0.8}
                }
            }
        }
        
        # 显示模拟结果
        print("\n📋 模拟结果:")
        for model, result in mock_results.items():
            print(f"  {model}: {'✅ 成功' if result['success'] else '❌ 失败'}")
            print(f"    响应时间: {result['raw_response']['metadata']['response_time']:.2f}秒")
            print(f"    响应内容: {result['raw_response']['response'][:50]}...")
            print()
        
        # 生成对比表格
        print("📊 模型对比表格:")
        print("-" * 80)
        print(f"{'模型':<20} {'状态':<10} {'响应时间':<12} {'评分':<8}")
        print("-" * 80)
        
        scores = {"gpt-4o-mini": 8.5, "claude-3-sonnet": 8.2, "gemini-pro": 7.8}
        
        for model, result in mock_results.items():
            status = "✅ 成功" if result['success'] else "❌ 失败"
            response_time = f"{result['raw_response']['metadata']['response_time']:.2f}s"
            score = f"{scores.get(model, 0):.1f}/10"
            print(f"{model:<20} {status:<10} {response_time:<12} {score:<8}")
        
        print("-" * 80)
        print("🏆 最佳模型: GPT-4o-mini (8.5/10)")
        
        print("\n✅ 快速演示完成！")
        print("💡 要运行完整演示，请配置API密钥后选择选项2")
    
    async def full_demo(self):
        """完整演示"""
        print("\n🚀 开始完整演示...")
        
        # 选择要测试的模型
        available_models = ModelFactory.get_available_models()
        print(f"\n📋 可用模型: {', '.join(available_models.keys())}")
        
        # 默认选择几个模型进行演示
        demo_models = ["gpt-4o-mini", "claude-3-sonnet", "gemini-pro"]
        print(f"🎯 演示模型: {', '.join(demo_models)}")
        
        # 选择数据类型
        data_types = DataGenerator.get_all_data_types()
        print(f"\n📊 数据类型: {', '.join(data_types)}")
        
        # 使用公司数据作为演示
        demo_data = DataGenerator.generate_company_data()
        print(f"📄 使用数据: {demo_data['description']}")
        
        try:
            # 初始化系统
            print("\n🔄 初始化系统...")
            await self.system.initialize_models(demo_models)
            
            # 运行对比
            print("🔄 运行模型对比...")
            results = await self.system.compare_models(
                "请分析这些公司数据，识别关键趋势和洞察",
                demo_data,
                demo_models,
                task_type="data_analysis"
            )
            
            # 显示结果
            print("\n📊 对比结果:")
            for model, result in results.items():
                if model != "evaluation":
                    if result.get("success"):
                        print(f"  ✅ {model}: 成功")
                        response = result.get("raw_response", {}).get("response", "")
                        print(f"     响应: {response[:100]}...")
                    else:
                        print(f"  ❌ {model}: 失败 - {result.get('error', '未知错误')}")
            
            # 保存结果
            self.system.export_results('demo_results.json')
            print("\n✅ 结果已保存到 demo_results.json")
            
        except Exception as e:
            print(f"❌ 演示运行失败: {str(e)}")
            print("💡 请检查API密钥配置和网络连接")
    
    def show_system_info(self):
        """显示系统信息"""
        print("\n📊 系统信息:")
        print(f"  支持模型数: {len(ModelFactory.get_available_models())}")
        print(f"  数据类型: {len(DataGenerator.get_all_data_types())}")
        print(f"  智能体类型: 3 (Researcher, TableGenerator, Evaluator)")
        print(f"  评估维度: 6 (质量、速度、逻辑、创造、实用、一致)")

async def main():
    """主函数"""
    demo = DemoRunner()
    
    # 显示系统信息
    demo.show_system_info()
    
    # 运行演示
    await demo.run_demo()
    
    print("\n🎉 演示结束！")
    print("📚 更多信息请查看 README.md")

if __name__ == "__main__":
    asyncio.run(main())
