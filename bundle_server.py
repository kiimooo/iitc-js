#!/usr/bin/env python3

"""IITC Bundle Web Server - 提供Web界面来创建插件包"""

import os
import json
import subprocess
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import webbrowser
import threading
import time

class BundleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """处理GET请求"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/':
            self.serve_main_page()
        elif parsed_path.path == '/api/plugins':
            self.serve_plugin_list()
        elif parsed_path.path == '/api/bundles':
            self.serve_bundle_list()
        elif parsed_path.path.startswith('/bundles/'):
            self.serve_bundle_file(parsed_path.path)
        else:
            self.send_error(404)
    
    def do_POST(self):
        """处理POST请求"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/api/create-bundle':
            self.create_bundle()
        else:
            self.send_error(404)
    
    def serve_main_page(self):
        """提供主页面"""
        html = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IITC 插件包创建器</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 1000px; margin: 0 auto; padding: 20px; background: #f5f5f5; }
        .container { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #333; text-align: center; }
        .bundle-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin: 20px 0; }
        .bundle-card { border: 2px solid #ddd; border-radius: 8px; padding: 20px; cursor: pointer; transition: all 0.3s; }
        .bundle-card:hover { border-color: #4CAF50; transform: translateY(-2px); }
        .bundle-card.selected { border-color: #4CAF50; background: #f0f8f0; }
        .bundle-title { font-size: 1.2em; font-weight: bold; margin-bottom: 10px; color: #4CAF50; }
        .bundle-description { color: #666; margin-bottom: 10px; }
        .plugin-count { background: #4CAF50; color: white; padding: 4px 8px; border-radius: 12px; font-size: 0.9em; }
        .custom-section { margin: 20px 0; padding: 20px; background: #f9f9f9; border-radius: 8px; }
        .plugin-selector { max-height: 300px; overflow-y: auto; border: 1px solid #ddd; padding: 10px; background: white; }
        .plugin-item { display: flex; align-items: center; padding: 5px; }
        .plugin-item input { margin-right: 10px; }
        .button { background: #4CAF50; color: white; padding: 12px 24px; border: none; border-radius: 5px; cursor: pointer; margin: 10px 5px; }
        .button:hover { background: #45a049; }
        .button:disabled { background: #ccc; cursor: not-allowed; }
        .status { padding: 15px; margin: 15px 0; border-radius: 5px; display: none; }
        .status.success { background: #d4edda; border: 1px solid #c3e6cb; color: #155724; }
        .status.error { background: #f8d7da; border: 1px solid #f5c6cb; color: #721c24; }
        .status.info { background: #d1ecf1; border: 1px solid #bee5eb; color: #0c5460; }
        .file-list { background: #f8f9fa; padding: 15px; border-radius: 5px; margin: 10px 0; }
        .file-item { display: flex; justify-content: space-between; align-items: center; padding: 8px; border-bottom: 1px solid #dee2e6; }
        .file-item:last-child { border-bottom: none; }
        .download-link { color: #007bff; text-decoration: none; }
        .download-link:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 IITC 插件包创建器</h1>
        
        <div id="bundle-section">
            <h2>选择预定义包</h2>
            <div class="bundle-grid" id="bundle-grid"></div>
        </div>
        
        <div class="custom-section">
            <h2>或创建自定义包</h2>
            <div class="plugin-selector" id="plugin-selector"></div>
            <div>已选择: <span id="selected-count">0</span> 个插件</div>
        </div>
        
        <div style="text-align: center;">
            <button class="button" onclick="createBundle()" id="create-btn">创建插件包</button>
            <button class="button" onclick="refreshFiles()">刷新文件列表</button>
        </div>
        
        <div id="status" class="status"></div>
        
        <div id="file-list" class="file-list" style="display: none;">
            <h3>生成的包文件</h3>
            <div id="files"></div>
        </div>
    </div>

    <script>
        const BUNDLES = {
            essential: { name: 'IITC 基础包', description: '包含最常用的基础功能插件', icon: '🎯' },
            full: { name: 'IITC 完整包', description: '包含大部分实用插件的完整包', icon: '📦' },
            mapping: { name: 'IITC 地图增强包', description: '专注于地图显示和导航功能', icon: '🗺️' },
            analysis: { name: 'IITC 分析包', description: '包含数据分析和统计功能', icon: '📊' },
            highlighter: { name: 'IITC 高亮包', description: '包含各种Portal高亮功能', icon: '🌟' },
            machina: { name: 'IITC Machina包', description: '专门针对Machina相关功能', icon: '🤖' }
        };

        let selectedBundle = 'essential';
        let selectedPlugins = new Set();
        let availablePlugins = [];

        async function loadPlugins() {
            try {
                const response = await fetch('/api/plugins');
                availablePlugins = await response.json();
                renderPluginSelector();
            } catch (error) {
                console.error('加载插件列表失败:', error);
            }
        }

        function renderBundleCards() {
            const grid = document.getElementById('bundle-grid');
            grid.innerHTML = '';
            
            Object.entries(BUNDLES).forEach(([key, bundle]) => {
                const card = document.createElement('div');
                card.className = `bundle-card ${key === selectedBundle ? 'selected' : ''}`;
                card.onclick = () => selectBundle(key);
                
                card.innerHTML = `
                    <div class="bundle-title">${bundle.icon} ${bundle.name}</div>
                    <div class="bundle-description">${bundle.description}</div>
                    <div class="plugin-count">预定义包</div>
                `;
                
                grid.appendChild(card);
            });
        }

        function renderPluginSelector() {
            const selector = document.getElementById('plugin-selector');
            selector.innerHTML = '';
            
            const categories = {};
            availablePlugins.forEach(plugin => {
                if (!categories[plugin.category]) {
                    categories[plugin.category] = [];
                }
                categories[plugin.category].push(plugin);
            });

            Object.entries(categories).forEach(([category, plugins]) => {
                const categoryHeader = document.createElement('div');
                categoryHeader.style.fontWeight = 'bold';
                categoryHeader.style.marginTop = '10px';
                categoryHeader.style.color = '#4CAF50';
                categoryHeader.textContent = `📁 ${category}`;
                selector.appendChild(categoryHeader);

                plugins.forEach(plugin => {
                    const item = document.createElement('div');
                    item.className = 'plugin-item';
                    
                    item.innerHTML = `
                        <input type="checkbox" id="plugin-${plugin.id}" onchange="togglePlugin('${plugin.id}')">
                        <label for="plugin-${plugin.id}">
                            <strong>${plugin.name}</strong><br>
                            <small>${plugin.description}</small>
                        </label>
                    `;
                    
                    selector.appendChild(item);
                });
            });
        }

        function selectBundle(bundleKey) {
            selectedBundle = bundleKey;
            renderBundleCards();
        }

        function togglePlugin(pluginId) {
            if (selectedPlugins.has(pluginId)) {
                selectedPlugins.delete(pluginId);
            } else {
                selectedPlugins.add(pluginId);
            }
            updateSelectedCount();
        }

        function updateSelectedCount() {
            document.getElementById('selected-count').textContent = selectedPlugins.size;
        }

        async function createBundle() {
            const button = document.getElementById('create-btn');
            const status = document.getElementById('status');
            
            button.disabled = true;
            status.style.display = 'block';
            status.className = 'status info';
            status.innerHTML = '🔨 正在创建插件包...';

            try {
                const requestData = {
                    type: selectedPlugins.size > 0 ? 'custom' : 'predefined',
                    bundle: selectedBundle,
                    plugins: Array.from(selectedPlugins)
                };

                const response = await fetch('/api/create-bundle', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(requestData)
                });

                const result = await response.json();

                if (result.success) {
                    status.className = 'status success';
                    status.innerHTML = `✅ ${result.message}`;
                    refreshFiles();
                } else {
                    status.className = 'status error';
                    status.innerHTML = `❌ ${result.error}`;
                }
            } catch (error) {
                status.className = 'status error';
                status.innerHTML = `❌ 创建失败: ${error.message}`;
            }

            button.disabled = false;
        }

        async function refreshFiles() {
            try {
                const response = await fetch('/api/bundles');
                const files = await response.json();
                
                const fileList = document.getElementById('file-list');
                const filesDiv = document.getElementById('files');
                
                if (files.length > 0) {
                    fileList.style.display = 'block';
                    filesDiv.innerHTML = files.map(file => `
                        <div class="file-item">
                            <span>${file.name}</span>
                            <a href="/bundles/${file.name}" class="download-link" download>下载</a>
                        </div>
                    `).join('');
                } else {
                    fileList.style.display = 'none';
                }
            } catch (error) {
                console.error('刷新文件列表失败:', error);
            }
        }

        // 初始化
        window.onload = function() {
            renderBundleCards();
            loadPlugins();
            refreshFiles();
        };
    </script>
</body>
</html>
        """
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(html.encode('utf-8'))
    
    def serve_plugin_list(self):
        """提供插件列表API"""
        try:
            # 运行Python脚本获取插件列表
            result = subprocess.run(['python', 'bundle_creator.py', '--generate-js'], 
                                  capture_output=True, text=True, cwd='.')
            
            if result.returncode == 0:
                # 读取生成的插件列表
                plugin_file = Path('plugin_list.js')
                if plugin_file.exists():
                    content = plugin_file.read_text(encoding='utf-8')
                    # 提取AVAILABLE_PLUGINS数组
                    import re
                    match = re.search(r'const AVAILABLE_PLUGINS = (\[.*?\]);', content, re.DOTALL)
                    if match:
                        plugins_str = match.group(1)
                        # 简单的JavaScript到JSON转换
                        plugins_str = plugins_str.replace("'", '"')
                        plugins = json.loads(plugins_str)
                        
                        self.send_response(200)
                        self.send_header('Content-type', 'application/json; charset=utf-8')
                        self.end_headers()
                        self.wfile.write(json.dumps(plugins, ensure_ascii=False).encode('utf-8'))
                        return
            
            # 如果失败，返回空列表
            self.send_response(200)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps([], ensure_ascii=False).encode('utf-8'))
            
        except Exception as e:
            self.send_error(500, str(e))
    
    def serve_bundle_list(self):
        """提供包文件列表API"""
        try:
            bundles_dir = Path('build/bundles')
            files = []
            
            if bundles_dir.exists():
                for file in bundles_dir.glob('*.user.js'):
                    files.append({
                        'name': file.name,
                        'size': file.stat().st_size,
                        'modified': file.stat().st_mtime
                    })
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps(files, ensure_ascii=False).encode('utf-8'))
            
        except Exception as e:
            self.send_error(500, str(e))
    
    def serve_bundle_file(self, path):
        """提供包文件下载"""
        try:
            filename = path.split('/')[-1]
            file_path = Path('build/bundles') / filename
            
            if file_path.exists() and file_path.suffix == '.js':
                self.send_response(200)
                self.send_header('Content-type', 'application/javascript; charset=utf-8')
                self.send_header('Content-Disposition', f'attachment; filename="{filename}"')
                self.end_headers()
                
                with open(file_path, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_error(404)
                
        except Exception as e:
            self.send_error(500, str(e))
    
    def create_bundle(self):
        """创建插件包API"""
        try:
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            if data['type'] == 'predefined':
                # 创建预定义包
                cmd = ['python', 'bundle_creator.py', '--bundle', data['bundle']]
            else:
                # 创建自定义包
                if not data['plugins']:
                    raise ValueError('请至少选择一个插件')
                cmd = ['python', 'bundle_creator.py', '--plugins'] + data['plugins']
            
            result = subprocess.run(cmd, capture_output=True, text=True, cwd='.')
            
            if result.returncode == 0:
                response = {
                    'success': True,
                    'message': '插件包创建成功！请查看下方的文件列表。'
                }
            else:
                response = {
                    'success': False,
                    'error': f'创建失败: {result.stderr}'
                }
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
            
        except Exception as e:
            response = {
                'success': False,
                'error': str(e)
            }
            self.send_response(500)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))

def start_server(port=8080):
    """启动Web服务器"""
    server = HTTPServer(('localhost', port), BundleHandler)
    print(f"🚀 IITC Bundle Server 启动成功!")
    print(f"📱 访问地址: http://localhost:{port}")
    print(f"🔧 在浏览器中打开上述地址来创建插件包")
    print(f"⏹️  按 Ctrl+C 停止服务器")
    
    # 自动打开浏览器
    def open_browser():
        time.sleep(1)
        webbrowser.open(f'http://localhost:{port}')
    
    threading.Thread(target=open_browser, daemon=True).start()
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")
        server.shutdown()

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='IITC Bundle Web Server')
    parser.add_argument('--port', '-p', type=int, default=8080, help='服务器端口')
    args = parser.parse_args()
    
    # 确保在正确的目录中
    if not Path('bundle_creator.py').exists():
        print("❌ 请在IITC项目根目录中运行此脚本")
        exit(1)
    
    start_server(args.port)