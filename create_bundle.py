#!/usr/bin/env python3

"""快速创建IITC插件包"""

import os
import sys
from pathlib import Path

def main():
    """主函数"""
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    print("🎯 IITC 插件包创建器")
    print("=" * 40)
    
    # 检查构建目录
    if not Path('build/compatible').exists():
        print("❌ 兼容版本未构建，正在构建...")
        exit_code = os.system("python build_compatible.py")
        if exit_code != 0:
            print("❌ 构建失败")
            sys.exit(1)
    
    print("\n📦 可用的预定义包:")
    print("1. essential   - 基础包 (6个常用插件)")
    print("2. full        - 完整包 (18个实用插件)")  
    print("3. mapping     - 地图增强包 (13个地图相关插件)")
    print("4. analysis    - 分析包 (10个数据分析插件)")
    print("5. highlighter - 高亮包 (10个Portal高亮插件)")
    print("6. machina     - Machina包 (6个Machina相关插件)")
    print("7. custom      - 自定义包 (手动选择插件)")
    
    choice = input("\n请选择要创建的包 (1-7): ").strip()
    
    bundle_map = {
        '1': 'essential',
        '2': 'full', 
        '3': 'mapping',
        '4': 'analysis',
        '5': 'highlighter',
        '6': 'machina',
        '7': 'custom'
    }
    
    if choice not in bundle_map:
        print("❌ 无效选择")
        sys.exit(1)
    
    bundle_name = bundle_map[choice]
    
    if bundle_name == 'custom':
        # 自定义包
        print("\n🔧 创建自定义包")
        print("请输入要包含的插件名称 (不含.user.js后缀)，用空格分隔:")
        print("例如: basemap-openstreetmap bookmarks draw-tools")
        
        plugins_input = input("插件列表: ").strip()
        if not plugins_input:
            print("❌ 没有输入插件")
            sys.exit(1)
        
        plugins = plugins_input.split()
        cmd = f'python bundle_creator.py --plugins {" ".join(plugins)}'
    else:
        # 预定义包
        cmd = f'python bundle_creator.py --bundle {bundle_name}'
    
    print(f"\n🚀 正在创建 {bundle_name} 包...")
    exit_code = os.system(cmd)
    
    if exit_code == 0:
        print("\n✅ 包创建成功!")
        print("\n📁 生成的文件位于: bundles/ 目录")
        print("📋 安装方法:")
        print("1. 在文件管理器中找到 bundles/ 目录下的 .user.js 文件")
        print("2. 将文件拖拽到Chrome浏览器窗口中")
        print("3. 在Tampermonkey弹出的对话框中点击'安装'")
        print("4. 只需要安装这一个文件，就包含了主脚本和所有选定的插件!")
        
        # 列出生成的文件
        bundles_dir = Path('bundles')
        if bundles_dir.exists():
            print(f"\n📦 生成的包文件:")
            for bundle_file in bundles_dir.glob('*.user.js'):
                print(f"   {bundle_file}")
    else:
        print("\n❌ 包创建失败")
        sys.exit(1)

if __name__ == "__main__":
    main()