#!/usr/bin/env python3

"""修复版本的IITC插件包创建器"""

import sys
from pathlib import Path
from bundle_creator import create_bundle

def main():
    """创建修复版本的插件包"""
    print("🔧 创建修复版本的IITC插件包")
    print("=" * 50)
    
    # 检查构建目录
    if not Path('build/compatible').exists():
        print("❌ 兼容版本未构建，正在构建...")
        import os
        exit_code = os.system("python build_compatible.py")
        if exit_code != 0:
            print("❌ 构建失败")
            sys.exit(1)
    
    # 创建所有预定义包
    bundles = ['essential', 'full', 'mapping', 'analysis', 'highlighter', 'machina']
    
    success_count = 0
    for bundle_name in bundles:
        print(f"\n📦 创建 {bundle_name} 包...")
        if create_bundle(bundle_name):
            success_count += 1
            print(f"✅ {bundle_name} 包创建成功")
        else:
            print(f"❌ {bundle_name} 包创建失败")
    
    print(f"\n🎉 完成！成功创建 {success_count}/{len(bundles)} 个插件包")
    print("\n📋 修复说明:")
    print("- 移除了插件代码的IIFE包装")
    print("- 插件的setup函数现在可以正确注册到bootPlugins系统")
    print("- 插件将在IITC启动时正确加载和初始化")
    
    print("\n🚀 使用方法:")
    print("1. 安装Tampermonkey或Violentmonkey")
    print("2. 将 build/bundles/ 目录中的 .user.js 文件拖拽到浏览器")
    print("3. 访问 https://intel.ingress.com 查看效果")
    
if __name__ == "__main__":
    main()