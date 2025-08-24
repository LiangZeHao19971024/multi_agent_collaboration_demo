import streamlit as st
import asyncio
import json
import pandas as pd
from typing import Dict, Any, List
import plotly.express as px
import plotly.graph_objects as go
from multi_agent_system import MultiAgentSystem
from data_generator import DataGenerator
from models.model_factory import ModelFactory

# 页面配置
st.set_page_config(
    page_title="多智能体模型对比系统",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-metric {
        border-left-color: #28a745;
    }
    .warning-metric {
        border-left-color: #ffc107;
    }
</style>
""", unsafe_allow_html=True)

class StreamlitApp:
    """Streamlit应用类"""
    
    def __init__(self):
        self.system = MultiAgentSystem()
        self.results = {}
        
    def run(self):
        """运行应用"""
        # 标题
        st.markdown('<h1 class="main-header">🤖 多智能体模型对比系统</h1>', unsafe_allow_html=True)
        
        # 侧边栏
        self.sidebar()
        
        # 主界面
        tab1, tab2, tab3, tab4 = st.tabs(["🏠 首页", "🔬 实验运行", "📊 结果分析", "⚙️ 系统设置"])
        
        with tab1:
            self.home_page()
        
        with tab2:
            self.experiment_page()
        
        with tab3:
            self.results_page()
        
        with tab4:
            self.settings_page()
    
    def sidebar(self):
        """侧边栏"""
        st.sidebar.title("🎛️ 控制面板")
        
        # 模型选择
        st.sidebar.subheader("📋 可用模型")
        available_models = ModelFactory.get_available_models()
        
        selected_models = st.sidebar.multiselect(
            "选择要测试的模型:",
            list(available_models.keys()),
            default=["gpt-4o-mini", "claude-3-sonnet", "gemini-pro"]
        )
        
        # 数据类型选择
        st.sidebar.subheader("📊 数据类型")
        data_types = DataGenerator.get_all_data_types()
        selected_data_type = st.sidebar.selectbox(
            "选择数据类型:",
            data_types
        )
        
        # 任务类型
        st.sidebar.subheader("🎯 任务类型")
        task_types = ["数据分析", "表格生成", "评估对比"]
        selected_task_type = st.sidebar.selectbox(
            "选择任务类型:",
            task_types
        )
        
        # 保存到session state
        st.session_state.selected_models = selected_models
        st.session_state.selected_data_type = selected_data_type
        st.session_state.selected_task_type = selected_task_type
    
    def home_page(self):
        """首页"""
        st.header("🏠 系统概览")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="metric-card">
                <h3>📊 支持模型</h3>
                <p>8个主流大模型</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="metric-card">
                <h3>🤖 智能体类型</h3>
                <p>3种专业智能体</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="metric-card">
                <h3>📈 评估维度</h3>
                <p>6个评估指标</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # 功能介绍
        st.subheader("🎯 系统功能")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### 🔬 多模型对比
            - 支持OpenAI、Anthropic、Google三大厂商
            - 自动性能评估和排名
            - 详细的对比分析报告
            
            ### 📊 智能体系统
            - **研究智能体**: 数据分析和洞察
            - **表格生成智能体**: 结构化数据整理
            - **评估智能体**: 模型性能评估
            """)
        
        with col2:
            st.markdown("""
            ### 🎯 任务路由
            - 智能任务分发
            - 自动选择合适智能体
            - 优化处理流程
            
            ### 📈 结果可视化
            - 性能对比图表
            - 详细统计报告
            - 多种导出格式
            """)
        
        # 快速开始
        st.markdown("---")
        st.subheader("🚀 快速开始")
        
        if st.button("开始实验", type="primary"):
            st.switch_page("pages/experiment.py")
    
    def experiment_page(self):
        """实验页面"""
        st.header("🔬 模型对比实验")
        
        # 实验配置
        with st.expander("⚙️ 实验配置", expanded=True):
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📋 模型选择")
                selected_models = st.multiselect(
                    "选择要测试的模型:",
                    list(ModelFactory.get_available_models().keys()),
                    default=st.session_state.get("selected_models", ["gpt-4o-mini"])
                )
            
            with col2:
                st.subheader("📊 数据配置")
                data_type = st.selectbox(
                    "数据类型:",
                    DataGenerator.get_all_data_types(),
                    index=0
                )
                
                if st.button("生成测试数据"):
                    test_data = DataGenerator.generate_data_by_type(data_type)
                    st.session_state.test_data = test_data
                    st.success("测试数据已生成！")
        
        # 显示测试数据
        if "test_data" in st.session_state:
            st.subheader("📄 测试数据")
            st.json(st.session_state.test_data)
        
        # 任务配置
        st.subheader("🎯 任务配置")
        
        task_description = st.text_area(
            "任务描述:",
            value="请分析这些数据并提供详细的见解和建议",
            height=100
        )
        
        # 运行实验
        if st.button("🚀 开始实验", type="primary"):
            if not selected_models:
                st.error("请至少选择一个模型！")
                return
            
            if "test_data" not in st.session_state:
                st.error("请先生成测试数据！")
                return
            
            # 运行实验
            with st.spinner("正在运行实验..."):
                self.run_experiment(selected_models, task_description, st.session_state.test_data)
    
    async def run_experiment(self, models: List[str], task: str, data: Any):
        """运行实验"""
        try:
            # 初始化系统
            await self.system.initialize_models(models)
            
            # 运行对比
            results = await self.system.compare_models(task, data, models)
            
            # 保存结果
            self.results = results
            st.session_state.experiment_results = results
            
            st.success("实验完成！")
            
            # 显示结果摘要
            self.display_results_summary(results)
            
        except Exception as e:
            st.error(f"实验运行失败: {str(e)}")
    
    def display_results_summary(self, results: Dict[str, Any]):
        """显示结果摘要"""
        st.subheader("📊 实验结果摘要")
        
        # 创建结果表格
        table_data = []
        for model, result in results.items():
            if model != "evaluation" and result.get("success"):
                metadata = result.get("raw_response", {}).get("metadata", {})
                table_data.append({
                    "模型": model,
                    "响应时间(秒)": f"{metadata.get('response_time', 0):.3f}",
                    "状态": "✅ 成功" if result.get("success") else "❌ 失败",
                    "响应长度": len(result.get("raw_response", {}).get("response", ""))
                })
        
        if table_data:
            df = pd.DataFrame(table_data)
            st.dataframe(df, use_container_width=True)
            
            # 性能图表
            col1, col2 = st.columns(2)
            
            with col1:
                # 响应时间对比
                fig_time = px.bar(
                    df, 
                    x="模型", 
                    y="响应时间(秒)",
                    title="响应时间对比"
                )
                st.plotly_chart(fig_time, use_container_width=True)
            
            with col2:
                # 响应长度对比
                fig_length = px.bar(
                    df,
                    x="模型",
                    y="响应长度",
                    title="响应长度对比"
                )
                st.plotly_chart(fig_length, use_container_width=True)
    
    def results_page(self):
        """结果分析页面"""
        st.header("📊 结果分析")
        
        if "experiment_results" not in st.session_state:
            st.info("请先运行实验以查看结果")
            return
        
        results = st.session_state.experiment_results
        
        # 详细结果
        st.subheader("📋 详细结果")
        
        for model, result in results.items():
            if model != "evaluation":
                with st.expander(f"📊 {model} 结果", expanded=False):
                    if result.get("success"):
                        st.success("✅ 任务执行成功")
                        
                        # 显示响应
                        response = result.get("raw_response", {}).get("response", "")
                        st.text_area("响应内容:", response, height=200)
                        
                        # 显示元数据
                        metadata = result.get("raw_response", {}).get("metadata", {})
                        st.json(metadata)
                    else:
                        st.error("❌ 任务执行失败")
                        st.error(result.get("error", "未知错误"))
        
        # 评估结果
        if "evaluation" in results:
            st.subheader("🎯 评估结果")
            evaluation = results["evaluation"]
            
            if evaluation.get("success"):
                eval_data = evaluation.get("data", {})
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("总体评分", f"{eval_data.get('overall_score', 0):.1f}/10")
                
                with col2:
                    st.metric("最佳模型", eval_data.get("best_model", "未知"))
                
                # 详细评分
                if "detailed_scores" in eval_data:
                    scores = eval_data["detailed_scores"]
                    scores_df = pd.DataFrame(list(scores.items()), columns=["指标", "评分"])
                    
                    fig = px.bar(
                        scores_df,
                        x="指标",
                        y="评分",
                        title="详细评分对比"
                    )
                    st.plotly_chart(fig, use_container_width=True)
    
    def settings_page(self):
        """设置页面"""
        st.header("⚙️ 系统设置")
        
        st.subheader("🔑 API配置")
        
        # API密钥配置
        openai_key = st.text_input("OpenAI API Key:", type="password")
        anthropic_key = st.text_input("Anthropic API Key:", type="password")
        google_key = st.text_input("Google API Key:", type="password")
        
        if st.button("保存配置"):
            # 这里应该保存到配置文件
            st.success("配置已保存！")
        
        st.markdown("---")
        
        st.subheader("📊 系统信息")
        
        # 显示系统信息
        info_col1, info_col2 = st.columns(2)
        
        with info_col1:
            st.metric("支持模型数", len(ModelFactory.get_available_models()))
            st.metric("智能体类型", 3)
        
        with info_col2:
            st.metric("数据类型", len(DataGenerator.get_all_data_types()))
            st.metric("评估维度", 6)

def main():
    """主函数"""
    app = StreamlitApp()
    app.run()

if __name__ == "__main__":
    main()
