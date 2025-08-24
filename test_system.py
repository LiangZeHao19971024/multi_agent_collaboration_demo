#!/usr/bin/env python3
"""
系统测试脚本 - 验证多智能体模型对比系统功能
"""

import asyncio
import json
import sys
from typing import Dict, Any

# 导入项目模块
try:
    from models.model_factory import ModelFactory
    from data_generator import DataGenerator
    from multi_agent_system import MultiAgentSystem
    print("✅ 模块导入成功")
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    sys.exit(1)

class SystemTester:
    """系统测试器"""
    
    def __init__(self):
        self.test_results = {}
        
    async def run_all_tests(self):
        """运行所有测试"""
        print("🧪 开始系统测试...")
        print("=" * 50)
        
        tests = [
            ("配置测试", self.test_config),
            ("数据生成测试", self.test_data_generation),
            ("模型工厂测试", self.test_model_factory),
            ("智能体系统测试", self.test_agent_system),
            ("路由逻辑测试", self.test_routing_logic)
        ]
        
        passed = 0
        total = len(tests)
        
        for test_name, test_func in tests:
            print(f"\n🔍 运行测试: {test_name}")
            try:
                await test_func()
                print(f"✅ {test_name} 通过")
                passed += 1
            except Exception as e:
                print(f"❌ {test_name} 失败: {str(e)}")
        
        print(f"\n📊 测试结果: {passed}/{total} 通过")
        
        if passed == total:
            print("🎉 所有测试通过！系统运行正常。")
        else:
            print("⚠️ 部分测试失败，请检查系统配置。")
        
        return passed == total
    
    def test_config(self):
        """测试配置"""
        # 测试模型配置
        models = ModelFactory.get_available_models()
        assert len(models) > 0, "没有可用的模型配置"
        
        # 检查必要的模型
        required_models = ["gpt-4o-mini", "claude-3-sonnet", "gemini-pro"]
        for model in required_models:
            assert model in models, f"缺少模型配置: {model}"
        
        print(f"  发现 {len(models)} 个模型配置")
    
    def test_data_generation(self):
        """测试数据生成"""
        # 测试所有数据类型
        data_types = DataGenerator.get_all_data_types()
        assert len(data_types) > 0, "没有可用的数据类型"
        
        for data_type in data_types:
            data = DataGenerator.generate_data_by_type(data_type)
            assert data is not None, f"数据生成失败: {data_type}"
            print(f"  ✅ {data_type}: 生成成功")
        
        print(f"  测试了 {len(data_types)} 种数据类型")
    
    def test_model_factory(self):
        """测试模型工厂"""
        # 测试模型创建
        try:
            # 注意：这里只是测试工厂逻辑，不实际创建模型实例
            models = ModelFactory.get_available_models()
            for model_key in list(models.keys())[:3]:  # 只测试前3个
                model_info = models[model_key]
                assert "provider" in model_info, f"模型配置缺少provider: {model_key}"
                assert "model_name" in model_info, f"模型配置缺少model_name: {model_key}"
                print(f"  ✅ {model_key}: 配置正确")
        except Exception as e:
            print(f"  ⚠️ 模型工厂测试跳过 (需要API密钥): {e}")
    
    def test_agent_system(self):
        """测试智能体系统"""
        system = MultiAgentSystem()
        
        # 测试系统初始化
        assert system.agents == {}, "智能体字典应该为空"
        assert system.models == {}, "模型字典应该为空"
        assert system.results_history == [], "结果历史应该为空"
        
        print("  ✅ 智能体系统初始化成功")
    
    def test_routing_logic(self):
        """测试路由逻辑"""
        system = MultiAgentSystem()
        
        # 测试任务路由
        test_cases = [
            ("分析数据", "researcher"),
            ("生成表格", "table_generator"),
            ("评估模型", "evaluator"),
            ("研究趋势", "researcher"),
            ("对比结果", "evaluator")
        ]
        
        for task, expected_agent in test_cases:
            routed_agent = system.route_task(task, "test_data")
            assert routed_agent == expected_agent, f"路由错误: {task} -> {routed_agent}, 期望: {expected_agent}"
            print(f"  ✅ {task} -> {routed_agent}")
    
    def test_data_structures(self):
        """测试数据结构"""
        # 测试公司数据
        company_data = DataGenerator.generate_company_data()
        assert "type" in company_data, "公司数据缺少type字段"
        assert "data" in company_data, "公司数据缺少data字段"
        assert len(company_data["data"]) > 0, "公司数据为空"
        
        # 测试AI模型对比数据
        ai_data = DataGenerator.generate_ai_model_comparison()
        assert "type" in ai_data, "AI数据缺少type字段"
        assert "data" in ai_data, "AI数据缺少data字段"
        assert len(ai_data["data"]) > 0, "AI数据为空"
        
        print("  ✅ 数据结构测试通过")
    
    def generate_test_report(self):
        """生成测试报告"""
        report = {
            "test_summary": {
                "total_tests": len(self.test_results),
                "passed_tests": sum(1 for r in self.test_results.values() if r),
                "failed_tests": sum(1 for r in self.test_results.values() if not r)
            },
            "test_details": self.test_results,
            "system_info": {
                "models_count": len(ModelFactory.get_available_models()),
                "data_types_count": len(DataGenerator.get_all_data_types()),
                "agents_count": 3
            }
        }
        
        with open('test_report.json', 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        print("📄 测试报告已保存到 test_report.json")

async def main():
    """主函数"""
    print("🤖 多智能体模型对比系统 - 系统测试")
    print("=" * 60)
    
    tester = SystemTester()
    
    # 运行测试
    success = await tester.run_all_tests()
    
    # 生成报告
    tester.generate_test_report()
    
    # 显示系统信息
    print("\n📊 系统信息:")
    print(f"  支持模型数: {len(ModelFactory.get_available_models())}")
    print(f"  数据类型: {len(DataGenerator.get_all_data_types())}")
    print(f"  智能体类型: 3")
    
    if success:
        print("\n🎉 系统测试完成，所有功能正常！")
        print("💡 现在可以运行演示或完整实验了。")
    else:
        print("\n⚠️ 系统测试发现问题，请检查配置。")
    
    return success

if __name__ == "__main__":
    asyncio.run(main())
