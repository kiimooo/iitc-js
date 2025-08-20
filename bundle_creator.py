#!/usr/bin/env python3

"""IITC Bundle Creator - 将主脚本和选定插件打包成一个文件"""

import json
import re
from pathlib import Path
from datetime import datetime

# 预定义的插件包 - 使用实际存在的插件
PLUGIN_BUNDLES = {
    'essential': {
        'name': 'IITC 基础包',
        'description': '包含最常用的基础功能插件',
        'plugins': [
            'basemap-openstreetmap',
            'bookmarks', 
            'draw-tools',
            'layer-count',
            'portal-level-numbers',
            'portal-names'
        ]
    },
    'full': {
        'name': 'IITC 完整包',
        'description': '包含大部分实用插件的完整包',
        'plugins': [
            'basemap-openstreetmap',
            'basemap-google-gray',
            'basemap-bing',
            'bookmarks',
            'draw-tools', 
            'layer-count',
            'portal-level-numbers',
            'portal-names',
            'sync',
            'keys',
            'highlight-portals-my-level',
            'portal-counts',
            'distance-to-portal',
            'linked-portals-show',
            'missions',
            'player-activity-tracker',
            'portals-list',
            'uniques'
        ]
    },
    'mapping': {
        'name': 'IITC 地图增强包',
        'description': '专注于地图显示和导航功能',
        'plugins': [
            'basemap-openstreetmap',
            'basemap-google-gray', 
            'basemap-bing',
            'basemap-stamen',
            'draw-tools',
            'layer-count',
            'portal-level-numbers',
            'portal-names',
            'distance-to-portal',
            'minimap',
            'scale-bar',
            'zoom-slider',
            'pan-control'
        ]
    },
    'analysis': {
        'name': 'IITC 分析包',
        'description': '包含数据分析和统计功能',
        'plugins': [
            'bookmarks',
            'portal-counts',
            'keys',
            'highlight-portals-my-level',
            'player-activity-tracker',
            'portals-list',
            'uniques',
            'ap-stats',
            'cross-links',
            'farms-find'
        ]
    },
    'highlighter': {
        'name': 'IITC 高亮包',
        'description': '包含各种Portal高亮功能',
        'plugins': [
            'basemap-openstreetmap',
            'highlight-portals-my-level',
            'highlight-high-level',
            'highlight-weakness',
            'highlight-missing-resonators',
            'highlight-needs-recharge',
            'highlight-ornaments',
            'highlight-level-color',
            'highlight-forgotten',
            'highlight-moved-portals'
        ]
    },
    'machina': {
        'name': 'IITC Machina包',
        'description': '专门针对Machina相关功能',
        'plugins': [
            'basemap-openstreetmap',
            'machina-tools',
            'machina-tracker',
            'highlight-ornaments',
            'portal-names',
            'draw-tools'
        ]
    }
}

def read_userscript_meta(file_path):
    """读取用户脚本的元数据"""
    try:
        content = file_path.read_text(encoding='utf-8')
        # 提取元数据块
        meta_match = re.search(r'// ==UserScript==(.*?)// ==/UserScript==', content, re.DOTALL)
        if meta_match:
            meta_content = meta_match.group(1)
            meta = {}
            for line in meta_content.split('\n'):
                line = line.strip()
                if line.startswith('// @'):
                    parts = line[3:].split(None, 1)
                    if len(parts) == 2:
                        key, value = parts
                        meta[key] = value
            return meta, content
    except Exception as e:
        print(f"读取文件失败 {file_path}: {e}")
    return None, None

def extract_plugin_code(content):
    """提取插件的核心代码（去除包装器）"""
    # 找到 wrapper 函数的开始和结束
    wrapper_start = content.find('function wrapper(plugin_info) {')
    if wrapper_start == -1:
        return None
    
    # 找到对应的结束括号
    brace_count = 0
    code_start = wrapper_start + len('function wrapper(plugin_info) {')
    
    for i, char in enumerate(content[code_start:], code_start):
        if char == '{':
            brace_count += 1
        elif char == '}':
            if brace_count == 0:
                # 找到了wrapper函数的结束
                plugin_code = content[code_start:i].strip()
                return plugin_code
            brace_count -= 1
    
    return None

def create_bundle(bundle_name, custom_plugins=None, output_dir=None):
    """创建插件包"""
    build_dir = Path('build/compatible')
    if not build_dir.exists():
        print("❌ 构建目录不存在，请先运行 python build_compatible.py")
        return False
    
    # 确定要包含的插件
    if custom_plugins:
        plugins = custom_plugins
        bundle_info = {
            'name': 'IITC 自定义包',
            'description': f'包含 {len(plugins)} 个自定义选择的插件'
        }
    else:
        if bundle_name not in PLUGIN_BUNDLES:
            print(f"❌ 未知的包名: {bundle_name}")
            print(f"可用的包: {', '.join(PLUGIN_BUNDLES.keys())}")
            return False
        bundle_info = PLUGIN_BUNDLES[bundle_name]
        plugins = bundle_info['plugins']
    
    # 读取主脚本
    main_script_path = build_dir / 'total-conversion-build.user.js'
    if not main_script_path.exists():
        print("❌ 主脚本文件不存在")
        return False
    
    main_meta, main_content = read_userscript_meta(main_script_path)
    if not main_meta:
        print("❌ 无法读取主脚本元数据")
        return False
    
    # 收集插件代码
    plugin_codes = []
    plugin_names = []
    plugins_dir = build_dir / 'plugins'
    
    for plugin_name in plugins:
        plugin_file = plugins_dir / f'{plugin_name}.user.js'
        if plugin_file.exists():
            plugin_meta, plugin_content = read_userscript_meta(plugin_file)
            if plugin_meta and plugin_content:
                plugin_code = extract_plugin_code(plugin_content)
                if plugin_code:
                    # 为每个插件创建独立的plugin_info
                    plugin_info_obj = {
                        'script': {
                            'version': plugin_meta.get('version', '1.0.0'),
                            'name': plugin_meta.get('name', plugin_name),
                            'description': plugin_meta.get('description', '')
                        },
                        'buildName': 'compatible',
                        'dateTimeVersion': '2025-08-20-102123',
                        'pluginId': plugin_name
                    }
                    
                    plugin_codes.append(f"""
// *** Plugin: {plugin_meta.get('name', plugin_name)} ***
// {plugin_meta.get('description', '')}
(function() {{
    var plugin_info = {json.dumps(plugin_info_obj)};
    
{plugin_code}
}})();
""")
                    plugin_names.append(plugin_meta.get('name', plugin_name))
                else:
                    print(f"⚠️ 无法提取插件代码: {plugin_name}")
            else:
                print(f"⚠️ 无法读取插件: {plugin_name}")
        else:
            print(f"⚠️ 插件文件不存在: {plugin_name}")
    
    if not plugin_codes:
        print("❌ 没有找到任何有效的插件")
        return False
    
    # 创建合并后的脚本
    timestamp = datetime.now().strftime('%Y%m%d.%H%M%S')
    bundle_version = f"{main_meta.get('version', '0.40.0')}.bundle.{timestamp}"
    
    # 修改元数据
    new_meta = []
    new_meta.append('// ==UserScript==')
    new_meta.append(f"// @name           {bundle_info['name']}")
    new_meta.append(f"// @version        {bundle_version}")
    new_meta.append(f"// @description    {bundle_info['description']} | 包含插件: {', '.join(plugin_names[:5])}{'...' if len(plugin_names) > 5 else ''}")
    new_meta.append(f"// @author         jonatkins (IITC) + Bundle Creator")
    new_meta.append(f"// @namespace      {main_meta.get('namespace', '')}")
    new_meta.append(f"// @run-at         document-end")
    new_meta.append(f"// @match          https://intel.ingress.com/*")
    new_meta.append(f"// @match          https://intel-x.ingress.com/*")
    new_meta.append(f"// @grant          none")
    new_meta.append(f"// @id             iitc-bundle-{bundle_name if not custom_plugins else 'custom'}")
    new_meta.append('// ==/UserScript==')
    new_meta.append('')
    new_meta.append(f'// *** IITC Bundle: {bundle_info["name"]} ***')
    new_meta.append(f'// Created: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
    new_meta.append(f'// Included plugins ({len(plugin_names)}): {", ".join(plugin_names)}')
    new_meta.append('')
    
    # 提取主脚本的核心代码（去除元数据）
    main_code_start = main_content.find('function wrapper(plugin_info) {')
    if main_code_start == -1:
        print("❌ 无法找到主脚本的wrapper函数")
        return False
    
    main_code = main_content[main_code_start:]
    
    # 在主脚本的setup之前插入插件代码
    setup_pos = main_code.find('setup.info = plugin_info;')
    if setup_pos != -1:
        # 在setup之前插入所有插件代码
        before_setup = main_code[:setup_pos]
        after_setup = main_code[setup_pos:]
        
        plugins_section = '\n// *** BUNDLED PLUGINS START ***\n'
        plugins_section += '\n'.join(plugin_codes)
        plugins_section += '\n// *** BUNDLED PLUGINS END ***\n\n'
        
        final_code = before_setup + plugins_section + after_setup
    else:
        # 如果找不到setup位置，就在最后添加
        final_code = main_code + '\n\n' + '\n'.join(plugin_codes)
    
    # 组合最终内容
    bundle_content = '\n'.join(new_meta) + '\n' + final_code
    
    # 输出文件
    output_dir = Path(output_dir) if output_dir else build_dir.parent / 'bundles'
    output_dir.mkdir(exist_ok=True)
    
    bundle_filename = f"iitc-{bundle_name if not custom_plugins else 'custom'}-bundle.user.js"
    bundle_path = output_dir / bundle_filename
    
    try:
        bundle_path.write_text(bundle_content, encoding='utf-8')
        print(f"✅ 成功创建包: {bundle_path}")
        print(f"📦 包含 {len(plugin_names)} 个插件:")
        for name in plugin_names:
            print(f"   - {name}")
        return True
    except Exception as e:
        print(f"❌ 创建包失败: {e}")
        return False

def list_available_plugins():
    """列出所有可用的插件"""
    plugins_dir = Path('build/compatible/plugins')
    if not plugins_dir.exists():
        print("❌ 插件目录不存在，请先运行构建")
        return []
    
    plugins = []
    for plugin_file in plugins_dir.glob('*.user.js'):
        meta, _ = read_userscript_meta(plugin_file)
        if meta:
            plugins.append({
                'id': plugin_file.stem,
                'name': meta.get('name', plugin_file.stem),
                'description': meta.get('description', ''),
                'category': meta.get('category', 'Misc')
            })
    
    return sorted(plugins, key=lambda x: (x['category'], x['name']))

def get_all_source_plugins():
    """从源码目录获取所有插件信息"""
    plugins_dir = Path('plugins')
    if not plugins_dir.exists():
        return []
    
    plugins = []
    for plugin_file in plugins_dir.glob('*.js'):
        # 跳过非插件文件
        if plugin_file.name in ['categories.json']:
            continue
            
        try:
            content = plugin_file.read_text(encoding='utf-8-sig')
            # 查找元数据
            meta_match = re.search(r'// @(\w+)\s+(.+)', content)
            name_match = re.search(r'// @name\s+(.+)', content)
            desc_match = re.search(r'// @description\s+(.+)', content)
            cat_match = re.search(r'// @category\s+(.+)', content)
            
            plugin_id = plugin_file.stem
            plugin_name = name_match.group(1).strip() if name_match else plugin_id
            plugin_desc = desc_match.group(1).strip() if desc_match else ''
            plugin_cat = cat_match.group(1).strip() if cat_match else 'Misc'
            
            # 清理插件名称
            if plugin_name.startswith('IITC plugin: '):
                plugin_name = plugin_name[13:]
            
            plugins.append({
                'id': plugin_id,
                'name': plugin_name,
                'description': plugin_desc,
                'category': plugin_cat
            })
        except Exception as e:
            print(f"⚠️ 读取插件失败 {plugin_file}: {e}")
            continue
    
    return sorted(plugins, key=lambda x: (x['category'], x['name']))

def interactive_bundle_creator():
    """交互式包创建器"""
    print("🎯 IITC 交互式包创建器")
    print("=" * 50)
    
    # 显示预定义包
    print("\n📦 预定义包:")
    for key, bundle in PLUGIN_BUNDLES.items():
        print(f"  {key}: {bundle['name']}")
        print(f"     {bundle['description']}")
        print(f"     包含 {len(bundle['plugins'])} 个插件")
        print()
    
    # 用户选择
    print("选择操作:")
    print("1. 使用预定义包")
    print("2. 创建自定义包")
    print("3. 列出所有可用插件")
    
    choice = input("\n请输入选择 (1-3): ").strip()
    
    if choice == '1':
        bundle_name = input(f"请输入包名 ({'/'.join(PLUGIN_BUNDLES.keys())}): ").strip()
        if bundle_name in PLUGIN_BUNDLES:
            return create_bundle(bundle_name)
        else:
            print("❌ 无效的包名")
            return False
    
    elif choice == '2':
        plugins = list_available_plugins()
        if not plugins:
            return False
        
        print(f"\n📋 可用插件 (共 {len(plugins)} 个):")
        categories = {}
        for plugin in plugins:
            cat = plugin['category']
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(plugin)
        
        for category, cat_plugins in categories.items():
            print(f"\n📁 {category}:")
            for i, plugin in enumerate(cat_plugins):
                print(f"  {plugin['id']}: {plugin['name']}")
                if plugin['description']:
                    print(f"     {plugin['description']}")
        
        print("\n请输入要包含的插件ID (用空格分隔):")
        selected = input("插件ID: ").strip().split()
        
        if selected:
            return create_bundle('custom', custom_plugins=selected)
        else:
            print("❌ 没有选择任何插件")
            return False
    
    elif choice == '3':
        plugins = list_available_plugins()
        print(f"\n📋 所有可用插件 (共 {len(plugins)} 个):")
        
        categories = {}
        for plugin in plugins:
            cat = plugin['category']
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(plugin)
        
        for category, cat_plugins in categories.items():
            print(f"\n📁 {category} ({len(cat_plugins)} 个):")
            for plugin in cat_plugins:
                print(f"  {plugin['id']}: {plugin['name']}")
                if plugin['description']:
                    print(f"     {plugin['description']}")
        return True
    
    else:
        print("❌ 无效的选择")
        return False

def generate_plugin_list_js():
    """生成JavaScript格式的插件列表"""
    plugins = get_all_source_plugins()
    
    js_content = """// 自动生成的插件列表
const AVAILABLE_PLUGINS = [
"""
    
    for plugin in plugins:
        js_content += f"""    {{ 
        id: '{plugin['id']}', 
        name: '{plugin['name'].replace("'", "\\'")}', 
        description: '{plugin['description'].replace("'", "\\'")}', 
        category: '{plugin['category']}' 
    }},
"""
    
    js_content += """];

// 按类别分组的插件
const PLUGINS_BY_CATEGORY = {};
AVAILABLE_PLUGINS.forEach(plugin => {
    if (!PLUGINS_BY_CATEGORY[plugin.category]) {
        PLUGINS_BY_CATEGORY[plugin.category] = [];
    }
    PLUGINS_BY_CATEGORY[plugin.category].push(plugin);
});
"""
    
    return js_content

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='IITC Bundle Creator - 创建插件包')
    parser.add_argument('--bundle', '-b', help='预定义包名 (essential/full/mapping/analysis/highlighter/machina)')
    parser.add_argument('--plugins', '-p', nargs='+', help='自定义插件列表')
    parser.add_argument('--output', '-o', help='输出目录')
    parser.add_argument('--list', '-l', action='store_true', help='列出所有可用插件')
    parser.add_argument('--interactive', '-i', action='store_true', help='交互式模式')
    parser.add_argument('--generate-js', action='store_true', help='生成JavaScript插件列表')
    
    args = parser.parse_args()
    
    if args.generate_js:
        js_content = generate_plugin_list_js()
        with open('plugin_list.js', 'w', encoding='utf-8') as f:
            f.write(js_content)
        print("✅ 已生成 plugin_list.js")
    elif args.list:
        plugins = get_all_source_plugins()
        print(f"找到 {len(plugins)} 个插件")
        
        # 按类别显示
        categories = {}
        for plugin in plugins:
            cat = plugin['category']
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(plugin)
        
        for category, cat_plugins in categories.items():
            print(f"\n📁 {category} ({len(cat_plugins)} 个):")
            for plugin in cat_plugins:
                print(f"  {plugin['id']}: {plugin['name']}")
                if plugin['description']:
                    print(f"     {plugin['description']}")
    elif args.interactive:
        interactive_bundle_creator()
    elif args.bundle:
        create_bundle(args.bundle, output_dir=args.output)
    elif args.plugins:
        create_bundle('custom', custom_plugins=args.plugins, output_dir=args.output)
    else:
        # 默认创建基础包
        print("🚀 创建默认基础包...")
        create_bundle('essential')