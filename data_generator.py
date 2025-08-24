import random
import json
from typing import Dict, Any, List

class DataGenerator:
    """数据生成器，用于生成各种测试数据"""
    
    @staticmethod
    def generate_company_data() -> Dict[str, Any]:
        """生成公司数据"""
        companies = [
            {"name": "腾讯", "industry": "科技", "revenue": 5545.5, "employees": 116213, "country": "中国"},
            {"name": "阿里巴巴", "industry": "电商", "revenue": 7172.9, "employees": 254941, "country": "中国"},
            {"name": "百度", "industry": "科技", "revenue": 1245.0, "employees": 45000, "country": "中国"},
            {"name": "字节跳动", "industry": "科技", "revenue": 800.0, "employees": 100000, "country": "中国"},
            {"name": "美团", "industry": "本地生活", "revenue": 1791.3, "employees": 100000, "country": "中国"},
            {"name": "京东", "industry": "电商", "revenue": 9515.9, "employees": 310000, "country": "中国"},
            {"name": "拼多多", "industry": "电商", "revenue": 1305.6, "employees": 8000, "country": "中国"},
            {"name": "网易", "industry": "游戏", "revenue": 876.1, "employees": 20000, "country": "中国"}
        ]
        
        return {
            "type": "company_data",
            "data": companies,
            "description": "中国主要互联网公司数据"
        }
    
    @staticmethod
    def generate_ai_model_comparison() -> Dict[str, Any]:
        """生成AI模型对比数据"""
        models = [
            {"name": "GPT-4", "provider": "OpenAI", "parameters": "1.76T", "performance": 9.2, "cost": "高", "speed": "中等"},
            {"name": "Claude-3", "provider": "Anthropic", "parameters": "200B", "performance": 8.8, "cost": "中等", "speed": "快"},
            {"name": "Gemini Pro", "provider": "Google", "parameters": "175B", "performance": 8.5, "cost": "低", "speed": "快"},
            {"name": "LLaMA-2", "provider": "Meta", "parameters": "70B", "performance": 7.8, "cost": "低", "speed": "中等"},
            {"name": "PaLM-2", "provider": "Google", "parameters": "340B", "performance": 8.0, "cost": "中等", "speed": "中等"}
        ]
        
        return {
            "type": "ai_model_comparison",
            "data": models,
            "description": "主流AI大模型对比数据"
        }
    
    @staticmethod
    def generate_student_performance() -> Dict[str, Any]:
        """生成学生成绩数据"""
        students = []
        subjects = ["数学", "语文", "英语", "物理", "化学"]
        
        for i in range(20):
            student = {
                "id": f"S{i+1:03d}",
                "name": f"学生{i+1}",
                "class": f"{(i//5)+1}班",
                "scores": {}
            }
            
            for subject in subjects:
                student["scores"][subject] = random.randint(60, 100)
            
            students.append(student)
        
        return {
            "type": "student_performance",
            "data": students,
            "description": "学生成绩数据"
        }
    
    @staticmethod
    def generate_sales_data() -> Dict[str, Any]:
        """生成销售数据"""
        months = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]
        regions = ["华东", "华南", "华北", "华中", "西南", "西北", "东北"]
        products = ["产品A", "产品B", "产品C", "产品D"]
        
        sales_data = []
        
        for month in months:
            for region in regions:
                for product in products:
                    sales_data.append({
                        "month": month,
                        "region": region,
                        "product": product,
                        "sales": random.randint(1000, 10000),
                        "revenue": random.randint(50000, 500000)
                    })
        
        return {
            "type": "sales_data",
            "data": sales_data,
            "description": "销售数据"
        }
    
    @staticmethod
    def generate_research_topic() -> str:
        """生成研究主题"""
        topics = [
            "人工智能在医疗领域的应用前景分析",
            "新能源汽车市场发展趋势研究",
            "远程办公对员工生产力的影响分析",
            "社交媒体对青少年心理健康的影响研究",
            "区块链技术在供应链管理中的应用",
            "5G技术对物联网发展的推动作用",
            "可持续发展理念在企业经营中的应用",
            "数字化转型对传统行业的影响分析"
        ]
        
        return random.choice(topics)
    
    @staticmethod
    def generate_complex_task() -> Dict[str, Any]:
        """生成复杂任务数据"""
        return {
            "task": "请分析以下数据并生成详细的报告，包括数据可视化建议和行动建议",
            "data": DataGenerator.generate_company_data(),
            "requirements": [
                "数据趋势分析",
                "关键指标识别",
                "对比分析",
                "可视化建议",
                "行动建议"
            ]
        }
    
    @staticmethod
    def get_all_data_types() -> List[str]:
        """获取所有数据类型"""
        return [
            "company_data",
            "ai_model_comparison", 
            "student_performance",
            "sales_data",
            "research_topic",
            "complex_task"
        ]
    
    @staticmethod
    def generate_data_by_type(data_type: str) -> Dict[str, Any]:
        """根据类型生成数据"""
        if data_type == "company_data":
            return DataGenerator.generate_company_data()
        elif data_type == "ai_model_comparison":
            return DataGenerator.generate_ai_model_comparison()
        elif data_type == "student_performance":
            return DataGenerator.generate_student_performance()
        elif data_type == "sales_data":
            return DataGenerator.generate_sales_data()
        elif data_type == "research_topic":
            return {"topic": DataGenerator.generate_research_topic()}
        elif data_type == "complex_task":
            return DataGenerator.generate_complex_task()
        else:
            raise ValueError(f"不支持的数据类型: {data_type}")
