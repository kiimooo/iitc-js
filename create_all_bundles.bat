@echo off
echo 🚀 正在创建所有IITC插件包...
echo.

echo 📦 创建基础包...
python bundle_creator.py --bundle essential
echo.

echo 📦 创建完整包...
python bundle_creator.py --bundle full
echo.

echo 📦 创建地图增强包...
python bundle_creator.py --bundle mapping
echo.

echo 📦 创建分析包...
python bundle_creator.py --bundle analysis
echo.

echo 📦 创建高亮包...
python bundle_creator.py --bundle highlighter
echo.

echo 📦 创建Machina包...
python bundle_creator.py --bundle machina
echo.

echo ✅ 所有包创建完成！
echo 📁 生成的文件位于 build\bundles\ 目录
echo.
pause