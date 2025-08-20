# 🎯 IITC 插件包创建指南

本指南介绍如何使用新的插件包创建工具来轻松选择和打包您需要的IITC插件。

## 🚀 快速开始

### 方法一：使用批处理文件 (Windows推荐)

双击运行 `create_bundle.bat`，按照菜单提示操作：

```
🎯 IITC 插件包创建器
========================

请选择创建方式:
  1. 交互式模式 (推荐)
  2. 快速创建预定义包
  3. 查看所有可用插件
  4. 搜索插件
  5. 退出
```

### 方法二：使用交互式脚本

```bash
python interactive_bundle_creator.py
```

提供完整的图形化菜单界面，支持：
- 浏览所有可用插件
- 按分类查看插件
- 交互式选择插件
- 实时预览选择结果

### 方法三：使用命令行工具

```bash
python quick_bundle.py [选项]
```

## 📦 预定义插件包

我们提供了6个精心设计的预定义包：

| 包名 | 插件数量 | 适用场景 |
|------|----------|----------|
| **essential** | 6个 | 新手用户，包含最基础的功能 |
| **full** | 18个 | 高级用户，功能最全面 |
| **mapping** | 13个 | 地图增强，导航和显示优化 |
| **analysis** | 10个 | 数据分析，统计和追踪 |
| **highlighter** | 10个 | Portal高亮，状态显示 |
| **machina** | 6个 | Machina专用功能 |

### 创建预定义包

```bash
# 查看所有预定义包
python quick_bundle.py --list-bundles

# 创建基础包
python quick_bundle.py --bundle essential

# 创建完整包
python quick_bundle.py --bundle full
```

## 🔧 自定义插件选择

### 查看所有可用插件

```bash
# 列出所有插件（按分类分组）
python quick_bundle.py --list-plugins

# 搜索特定插件
python quick_bundle.py --search "map"
python quick_bundle.py --search "portal"
python quick_bundle.py --search "highlight"
```

### 创建自定义包

```bash
# 指定插件ID创建包
python quick_bundle.py --plugins bookmarks draw-tools keys

# 指定包名称
python quick_bundle.py --plugins bookmarks draw-tools --name my-pack

# 按分类创建包
python quick_bundle.py --category "Map Tiles"
```

## 📋 插件分类说明

### 🗺️ Map Tiles (地图图层)
- **basemap-openstreetmap**: OpenStreetMap地图
- **basemap-google-gray**: 灰色Google地图
- **basemap-bing**: Bing地图
- **basemap-gaode**: 高德地图
- 等等...

### 🎮 Controls (控件)
- **bookmarks**: 书签功能
- **minimap**: 小地图
- **zoom-slider**: 缩放滑块
- **pan-control**: 平移控制
- 等等...

### 🎨 Draw (绘图)
- **draw-tools**: 绘图工具
- **cross-links**: 交叉链接
- **done-links**: 完成链接
- 等等...

### 🌟 Highlighter (高亮)
- **highlight-portals-my-level**: 按等级高亮
- **highlight-weakness**: 弱点高亮
- **highlight-missing-resonators**: 缺失共振器高亮
- 等等...

### 📊 Info (信息)
- **ap-stats**: AP统计
- **portal-counts**: Portal计数
- **missions**: 任务信息
- 等等...

### 🗂️ Layer (图层)
- **portal-level-numbers**: Portal等级数字
- **portal-names**: Portal名称
- **keys-on-map**: 地图上的钥匙
- 等等...

## 💡 使用技巧

### 1. 搜索插件

使用关键词快速找到需要的插件：

```bash
# 搜索地图相关插件
python quick_bundle.py --search map

# 搜索高亮相关插件
python quick_bundle.py --search highlight

# 搜索Portal相关插件
python quick_bundle.py --search portal
```

### 2. 按需求选择包

- **新手用户**: 选择 `essential` 包
- **地图导航**: 选择 `mapping` 包
- **数据分析**: 选择 `analysis` 包
- **Portal管理**: 选择 `highlighter` 包
- **全功能**: 选择 `full` 包

### 3. 自定义组合

根据个人需求组合插件：

```bash
# 基础 + 地图增强
python quick_bundle.py --plugins basemap-openstreetmap bookmarks draw-tools minimap

# 高亮 + 分析
python quick_bundle.py --plugins highlight-portals-my-level portal-counts keys
```

## 📁 输出文件

创建的插件包保存在 `build/bundles/` 目录中：

```
build/bundles/
├── iitc-essential-bundle.user.js
├── iitc-full-bundle.user.js
├── iitc-mapping-bundle.user.js
├── iitc-analysis-bundle.user.js
├── iitc-highlighter-bundle.user.js
├── iitc-machina-bundle.user.js
└── iitc-custom-bundle.user.js
```

## 🔧 安装和使用

1. **安装用户脚本管理器**
   - Chrome: 安装 [Tampermonkey](https://chrome.google.com/webstore/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo)
   - Firefox: 安装 [Greasemonkey](https://addons.mozilla.org/firefox/addon/greasemonkey/)

2. **安装插件包**
   - 将生成的 `.user.js` 文件拖拽到浏览器窗口
   - 或者在用户脚本管理器中点击 "安装脚本"

3. **访问Intel地图**
   - 打开 https://intel.ingress.com
   - 插件将自动加载和运行

## ❓ 常见问题

### Q: 如何更新插件包？
A: 重新运行创建脚本，生成新的包文件并重新安装。

### Q: 可以同时安装多个包吗？
A: 不建议，可能会有冲突。建议只安装一个包含所需功能的包。

### Q: 如何知道哪些插件适合我？
A: 使用搜索功能查找相关插件，或者先试用 `essential` 包。

### Q: 插件包太大怎么办？
A: 使用自定义选择，只包含真正需要的插件。

## 🆘 获取帮助

```bash
# 查看命令行帮助
python quick_bundle.py --help

# 启动交互模式
python quick_bundle.py --interactive
```

---

**享受增强的Ingress Intel地图体验！** 🎉