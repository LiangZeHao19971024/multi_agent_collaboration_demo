@echo off
chcp 65001 >nul
title 多智能体模型对比系统

echo.
echo ========================================
echo    🤖 多智能体模型对比系统
echo ========================================
echo.

:menu
echo 请选择运行模式:
echo.
echo 1. 安装依赖包
echo 2. 运行演示 (推荐)
echo 3. 运行完整实验
echo 4. 启动Web界面
echo 5. 退出
echo.

set /p choice=请输入选择 (1-5): 

if "%choice%"=="1" goto install
if "%choice%"=="2" goto demo
if "%choice%"=="3" goto full
if "%choice%"=="4" goto web
if "%choice%"=="5" goto exit
goto menu

:install
echo.
echo 🔧 正在安装依赖包...
pip install -r requirements.txt
if %errorlevel% equ 0 (
    echo ✅ 依赖包安装成功！
) else (
    echo ❌ 依赖包安装失败，请检查网络连接
)
pause
goto menu

:demo
echo.
echo 🎬 启动演示模式...
python run_demo.py
pause
goto menu

:full
echo.
echo 🚀 启动完整实验...
python main.py
pause
goto menu

:web
echo.
echo 🌐 启动Web界面...
echo 请在浏览器中打开: http://localhost:8501
streamlit run app.py
pause
goto menu

:exit
echo.
echo 👋 感谢使用多智能体模型对比系统！
pause
exit
