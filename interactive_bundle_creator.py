#!/usr/bin/env python3

"""交互式IITC插件包创建器"""

import os
import sys
from pathlib import Path
from bundle_creator import create_bundle, get_all_source_plugins, PLUGIN_BUNDLES

def clear_screen():
    """清屏"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """打印标题"""
    print("🎯 IITC 交互式插件包创建器")
    print("=" * 50)
    print()

def show_predefined_bundles():
    """显示预定义包"""
    print("📦 预定义插件包:")
    print()
    for i, (bundle_id, bundle_info) in enumerate(PLUGIN_BUNDLES.items(), 1):
        plugin_count = len(bundle_info['plugins'])
        print(f"  {i}. {bundle_info['name']} ({plugin_count}个插件)")
        print(f"     {bundle_info['description']}")
        print(f"     插件: {', '.join(bundle_info['plugins'][:3])}{'...' if plugin_count > 3 else ''}")
        print()

def show_all_plugins():
    """显示所有可用插件"""
    plugins = get_all_source_plugins()
    if not plugins:
        print("❌ 没有找到可用插件")
        return []
    
    # 按分类分组
    categories = {}
    for plugin in plugins:
        category = plugin['category']
        if category not in categories:
            categories[category] = []
        categories[category].append(plugin)
    
    print("🔧 所有可用插件 (按分类):")
    print()
    
    plugin_list = []
    index = 1
    
    for category, category_plugins in sorted(categories.items()):
        print(f"📁 {category} ({len(category_plugins)}个):")
        for plugin in sorted(category_plugins, key=lambda x: x['name']):
            print(f"  {index:2d}. {plugin['name']} ({plugin['id']})")
            if plugin['description']:
                print(f"      {plugin['description']}")
            plugin_list.append(plugin)
            index += 1
        print()
    
    return plugin_list

def select_plugins_interactive(plugin_list):
    """交互式选择插件"""
    selected = []
    
    while True:
        print(f"\n已选择 {len(selected)} 个插件: {', '.join([p['name'] for p in selected])}")
        print("\n选择操作:")
        print("  a. 添加插件 (输入插件编号，用空格分隔)")
        print("  r. 移除插件 (输入插件编号)")
        print("  l. 列出所有插件")
        print("  s. 显示已选插件详情")
        print("  c. 清空选择")
        print("  d. 完成选择")
        print("  q. 退出")
        
        choice = input("\n请选择: ").strip().lower()
        
        if choice == 'q':
            return None
        elif choice == 'd':
            if selected:
                return selected
            else:
                print("❌ 请至少选择一个插件")
        elif choice == 'c':
            selected.clear()
            print("✅ 已清空选择")
        elif choice == 'l':
            show_all_plugins()
        elif choice == 's':
            if selected:
                print("\n📋 已选插件详情:")
                for i, plugin in enumerate(selected, 1):
                    print(f"  {i}. {plugin['name']} ({plugin['id']})")
                    if plugin['description']:
                        print(f"     {plugin['description']}")
            else:
                print("❌ 没有选择任何插件")
        elif choice == 'a':
            try:
                numbers = input("请输入插件编号 (用空格分隔): ").strip().split()
                for num_str in numbers:
                    num = int(num_str)
                    if 1 <= num <= len(plugin_list):
                        plugin = plugin_list[num - 1]
                        if plugin not in selected:
                            selected.append(plugin)
                            print(f"✅ 已添加: {plugin['name']}")
                        else:
                            print(f"⚠️ 已存在: {plugin['name']}")
                    else:
                        print(f"❌ 无效编号: {num}")
            except ValueError:
                print("❌ 请输入有效的数字")
        elif choice == 'r':
            if not selected:
                print("❌ 没有可移除的插件")
                continue
            try:
                print("\n当前已选插件:")
                for i, plugin in enumerate(selected, 1):
                    print(f"  {i}. {plugin['name']}")
                num = int(input("请输入要移除的插件编号: ").strip())
                if 1 <= num <= len(selected):
                    removed = selected.pop(num - 1)
                    print(f"✅ 已移除: {removed['name']}")
                else:
                    print(f"❌ 无效编号: {num}")
            except ValueError:
                print("❌ 请输入有效的数字")
        else:
            print("❌ 无效选择")

def get_bundle_name():
    """获取包名称"""
    while True:
        name = input("\n请输入包名称 (留空使用'custom'): ").strip()
        if not name:
            return 'custom'
        # 验证名称
        if name.replace('-', '').replace('_', '').isalnum():
            return name
        else:
            print("❌ 包名称只能包含字母、数字、连字符和下划线")

def main():
    """主函数"""
    # 检查构建目录
    if not Path('build/compatible').exists():
        print("❌ 兼容版本未构建，正在构建...")
        exit_code = os.system("python build_compatible.py")
        if exit_code != 0:
            print("❌ 构建失败")
            sys.exit(1)
    
    while True:
        clear_screen()
        print_header()
        
        print("请选择创建方式:")
        print("  1. 使用预定义包")
        print("  2. 自定义选择插件")
        print("  3. 查看所有可用插件")
        print("  4. 打开可视化插件选择器")
        print("  5. 退出")
        
        choice = input("\n请选择 (1-5): ").strip()
        
        if choice == '5':
            print("👋 再见！")
            break
        elif choice == '4':
            clear_screen()
            print_header()
            print("🌐 正在打开可视化插件选择器...")
            print("\n插件选择器将在您的默认浏览器中打开。")
            print("您可以在网页中选择插件，然后复制插件ID列表。")
            print("\n使用方法:")
            print("1. 在网页中选择您需要的插件")
            print("2. 点击'复制插件ID'按钮")
            print("3. 回到这里，选择'自定义选择插件'")
            print("4. 粘贴插件ID列表")
            
            try:
                import webbrowser
                import os
                
                # 获取当前脚本目录
                script_dir = os.path.dirname(os.path.abspath(__file__))
                html_path = os.path.join(script_dir, 'plugin_selector.html')
                
                # 转换为file:// URL
                file_url = 'file:///' + html_path.replace('\\', '/')
                
                # 打开浏览器
                webbrowser.open(file_url)
                print(f"\n✅ 已打开插件选择器: {file_url}")
                
            except Exception as e:
                print(f"\n❌ 无法打开浏览器: {e}")
                print("请手动打开 plugin_selector.html 文件")
            
            input("\n按回车键继续...")
        elif choice == '1':
            clear_screen()
            print_header()
            show_predefined_bundles()
            
            try:
                bundle_choice = int(input("请选择预定义包 (1-6): ").strip())
                bundle_keys = list(PLUGIN_BUNDLES.keys())
                if 1 <= bundle_choice <= len(bundle_keys):
                    bundle_name = bundle_keys[bundle_choice - 1]
                    print(f"\n🚀 正在创建 {PLUGIN_BUNDLES[bundle_name]['name']}...")
                    if create_bundle(bundle_name):
                        print("\n✅ 创建成功！")
                        input("按回车键继续...")
                    else:
                        print("\n❌ 创建失败！")
                        input("按回车键继续...")
                else:
                    print("❌ 无效选择")
                    input("按回车键继续...")
            except ValueError:
                print("❌ 请输入有效数字")
                input("按回车键继续...")
        
        elif choice == '2':
            clear_screen()
            print_header()
            
            plugin_list = show_all_plugins()
            if not plugin_list:
                input("按回车键继续...")
                continue
            
            selected_plugins = select_plugins_interactive(plugin_list)
            if selected_plugins:
                bundle_name = get_bundle_name()
                plugin_ids = [p['id'] for p in selected_plugins]
                
                print(f"\n🚀 正在创建自定义包 '{bundle_name}'...")
                print(f"包含插件: {', '.join([p['name'] for p in selected_plugins])}")
                
                if create_bundle(bundle_name, custom_plugins=plugin_ids):
                    print("\n✅ 创建成功！")
                    print(f"文件位置: build/bundles/iitc-{bundle_name}-bundle.user.js")
                else:
                    print("\n❌ 创建失败！")
                
                input("按回车键继续...")
        
        elif choice == '3':
            clear_screen()
            print_header()
            show_all_plugins()
            input("\n按回车键继续...")
        
        else:
            print("❌ 无效选择")
            input("按回车键继续...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 用户取消操作")
        sys.exit(0)