#!/usr/bin/env python3

"""快速IITC插件包创建器"""

import sys
import argparse
from pathlib import Path
from bundle_creator import create_bundle, get_all_source_plugins, PLUGIN_BUNDLES

def list_predefined_bundles():
    """列出预定义包"""
    print("📦 可用的预定义包:")
    print()
    for bundle_id, bundle_info in PLUGIN_BUNDLES.items():
        plugin_count = len(bundle_info['plugins'])
        print(f"  {bundle_id:12} - {bundle_info['name']} ({plugin_count}个插件)")
        print(f"  {'':12}   {bundle_info['description']}")
        print()

def list_all_plugins():
    """列出所有插件"""
    plugins = get_all_source_plugins()
    if not plugins:
        print("❌ 没有找到可用插件")
        return
    
    # 按分类分组
    categories = {}
    for plugin in plugins:
        category = plugin['category']
        if category not in categories:
            categories[category] = []
        categories[category].append(plugin)
    
    print(f"🔧 所有可用插件 (共{len(plugins)}个):")
    print()
    
    for category, category_plugins in sorted(categories.items()):
        print(f"📁 {category} ({len(category_plugins)}个):")
        for plugin in sorted(category_plugins, key=lambda x: x['name']):
            print(f"  {plugin['id']:25} - {plugin['name']}")
            if plugin['description']:
                print(f"  {'':25}   {plugin['description']}")
        print()

def search_plugins(query):
    """搜索插件"""
    plugins = get_all_source_plugins()
    query = query.lower()
    
    matches = []
    for plugin in plugins:
        if (query in plugin['id'].lower() or 
            query in plugin['name'].lower() or 
            query in plugin['description'].lower() or
            query in plugin['category'].lower()):
            matches.append(plugin)
    
    if matches:
        print(f"🔍 搜索 '{query}' 的结果 (共{len(matches)}个):")
        print()
        for plugin in matches:
            print(f"  {plugin['id']:25} - {plugin['name']} [{plugin['category']}]")
            if plugin['description']:
                print(f"  {'':25}   {plugin['description']}")
        print()
    else:
        print(f"❌ 没有找到包含 '{query}' 的插件")

def create_bundle_by_category(category):
    """按分类创建包"""
    plugins = get_all_source_plugins()
    category_plugins = [p for p in plugins if p['category'].lower() == category.lower()]
    
    if not category_plugins:
        print(f"❌ 没有找到分类 '{category}' 的插件")
        return False
    
    plugin_ids = [p['id'] for p in category_plugins]
    bundle_name = f"{category.lower()}-pack"
    
    print(f"🚀 创建 {category} 分类包...")
    print(f"包含 {len(plugin_ids)} 个插件: {', '.join([p['name'] for p in category_plugins])}")
    
    return create_bundle(bundle_name, custom_plugins=plugin_ids)

def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='快速IITC插件包创建器',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python quick_bundle.py --list-bundles                    # 列出预定义包
  python quick_bundle.py --list-plugins                    # 列出所有插件
  python quick_bundle.py --search map                      # 搜索包含'map'的插件
  python quick_bundle.py --bundle essential                # 创建基础包
  python quick_bundle.py --plugins bookmarks draw-tools    # 创建自定义包
  python quick_bundle.py --category Controls               # 创建Controls分类包
  python quick_bundle.py --interactive                     # 启动交互模式
        """
    )
    
    # 信息查看选项
    info_group = parser.add_argument_group('信息查看')
    info_group.add_argument('--list-bundles', '-lb', action='store_true', 
                           help='列出所有预定义包')
    info_group.add_argument('--list-plugins', '-lp', action='store_true', 
                           help='列出所有可用插件')
    info_group.add_argument('--search', '-s', metavar='QUERY', 
                           help='搜索插件')
    
    # 创建选项
    create_group = parser.add_argument_group('创建包')
    create_group.add_argument('--bundle', '-b', metavar='NAME', 
                             help='创建预定义包 (essential/full/mapping/analysis/highlighter/machina)')
    create_group.add_argument('--plugins', '-p', nargs='+', metavar='PLUGIN', 
                             help='创建自定义包，指定插件ID列表')
    create_group.add_argument('--category', '-c', metavar='CATEGORY', 
                             help='按分类创建包')
    create_group.add_argument('--name', '-n', metavar='NAME', default='custom',
                             help='自定义包名称 (默认: custom)')
    
    # 其他选项
    parser.add_argument('--interactive', '-i', action='store_true', 
                       help='启动交互式模式')
    parser.add_argument('--selector', action='store_true', 
                       help='打开可视化插件选择器')
    parser.add_argument('--output', '-o', metavar='DIR', 
                       help='输出目录')
    
    args = parser.parse_args()
    
    # 检查构建目录
    if not Path('build/compatible').exists():
        print("❌ 兼容版本未构建，正在构建...")
        import os
        exit_code = os.system("python build_compatible.py")
        if exit_code != 0:
            print("❌ 构建失败")
            sys.exit(1)
    
    # 处理参数
    if args.list_bundles:
        list_predefined_bundles()
    
    elif args.list_plugins:
        list_all_plugins()
    
    elif args.search:
        search_plugins(args.search)
    
    elif args.bundle:
        if args.bundle in PLUGIN_BUNDLES:
            print(f"🚀 创建预定义包: {PLUGIN_BUNDLES[args.bundle]['name']}")
            if create_bundle(args.bundle, output_dir=args.output):
                print("✅ 创建成功！")
            else:
                print("❌ 创建失败！")
                sys.exit(1)
        else:
            print(f"❌ 未知的预定义包: {args.bundle}")
            print("可用的包:", ', '.join(PLUGIN_BUNDLES.keys()))
            sys.exit(1)
    
    elif args.plugins:
        print(f"🚀 创建自定义包: {args.name}")
        print(f"包含插件: {', '.join(args.plugins)}")
        if create_bundle(args.name, custom_plugins=args.plugins, output_dir=args.output):
            print("✅ 创建成功！")
        else:
            print("❌ 创建失败！")
            sys.exit(1)
    
    elif args.category:
        if create_bundle_by_category(args.category):
            print("✅ 创建成功！")
        else:
            print("❌ 创建失败！")
            sys.exit(1)
    
    elif args.interactive:
        # 启动交互模式
        import subprocess
        subprocess.run([sys.executable, 'interactive_bundle_creator.py'])
    
    elif args.selector:
        # 打开可视化插件选择器
        print("🌐 正在打开可视化插件选择器...")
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
            print(f"✅ 已打开插件选择器: {file_url}")
            print("\n使用方法:")
            print("1. 在网页中选择您需要的插件")
            print("2. 点击'复制插件ID'按钮")
            print("3. 使用复制的插件ID创建包:")
            print("   python quick_bundle.py --plugins <插件ID列表> --name <包名称>")
            
        except Exception as e:
            print(f"❌ 无法打开浏览器: {e}")
            print("请手动打开 plugin_selector.html 文件")
    
    else:
        # 没有参数，显示帮助
        parser.print_help()
        print("\n💡 提示:")
        print("  --interactive  启动交互模式")
        print("  --selector     打开可视化插件选择器")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 用户取消操作")
        sys.exit(0)