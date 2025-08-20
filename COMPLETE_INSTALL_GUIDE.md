# 🚀 IITC 完整安装指南

## 🎯 概述

这个修改版的IITC解决了原版强制接管脚本管理器的问题，并提供了更便捷的插件包功能。现在你可以：

- ✅ 与其他用户脚本管理器和谐共存
- ✅ 一键安装包含多个插件的单一文件
- ✅ 从69个官方插件中自由选择
- ✅ 使用6种预定义包或创建自定义包

## 📦 可用的插件包

### 🎯 基础包 (essential)
**适合新手用户**
- 6个最常用插件
- 包含：OpenStreetMap、书签、绘图工具、图层计数、Portal等级、Portal名称

### 📦 完整包 (full)  
**适合高级用户**
- 18个精选实用插件
- 功能最全面，包含地图、分析、管理等各方面功能

### 🗺️ 地图增强包 (mapping)
**专注地图功能**
- 13个地图相关插件
- 包含多种地图图层、导航工具、地图控件

### 📊 分析包 (analysis)
**专注数据分析**
- 10个数据分析插件
- 包含统计、追踪、农场查找等功能

### 🌟 高亮包 (highlighter)
**Portal高亮功能**
- 10个Portal高亮插件
- 各种Portal状态和属性的可视化显示

### 🤖 Machina包 (machina)
**Machina专用功能**
- 6个Machina相关插件
- 专门针对Machina活动的工具和追踪

## 🚀 安装方法

### 方法一：快速安装（推荐）

1. **安装Tampermonkey**
   - 访问 [Chrome Web Store](https://chrome.google.com/webstore/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo)
   - 点击"添加至Chrome"

2. **创建插件包**
   ```bash
   python create_bundle.py
   ```
   选择你需要的包类型（1-7）

3. **安装包文件**
   - 在 `bundles/` 目录找到生成的 `.user.js` 文件
   - 拖拽到Chrome浏览器窗口
   - 在Tampermonkey中点击"安装"

### 方法二：可视化选择

1. **打开选择器**
   - 双击 `bundle_selector.html`

2. **选择包类型**
   - 预定义包：选择一个现成的包
   - 自定义包：从69个插件中自由选择

3. **创建并安装**
   - 点击"创建插件包"
   - 安装生成的文件

### 方法三：传统安装

1. **构建兼容版本**
   ```bash
   python build_compatible.py
   ```

2. **分别安装**
   - 主脚本：`build/compatible/total-conversion-build.user.js`
   - 插件：从 `build/compatible/plugins/` 中选择需要的插件

## 📋 完整插件列表

### 🗺️ 地图图层 (Map Tiles) - 8个
- OpenStreetMap、Bing地图、Google灰色地图、高德地图等

### 🎮 控件 (Controls) - 6个  
- 书签、小地图、缩放滑块、平移控制等

### 🎨 绘图 (Draw) - 5个
- 绘图工具、交叉链接、完成链接、飞行链接等

### 🌟 高亮 (Highlighter) - 11个
- 按等级高亮、弱点高亮、缺失共振器、需要充电等

### 📊 信息 (Info) - 8个
- AP统计、计分板、任务、玩家等级猜测等

### 🗂️ 图层 (Layer) - 15个
- Portal等级数字、Portal名称、农场查找、区域显示等

### 🔧 其他 (Misc) - 5个
- 钥匙管理、数据同步、独特Portal、隐私视图等

### 🔍 Portal信息 (Portal Info) - 4个
- 距离显示、链接Portal、共振器能量百分比等

### ⚙️ 调整 (Tweaks) - 5个
- 链接方向、禁用滚轮缩放、中国地图偏移修正等

### 💾 缓存 (Cache) - 1个
- Portal缓存功能

### 🐛 调试 (Debug) - 1个
- 调试控制台

## 🛠️ 高级功能

### 命令行操作

```bash
# 列出所有可用插件
python bundle_creator.py --list

# 创建特定包
python bundle_creator.py --bundle full

# 创建自定义包
python bundle_creator.py --plugins basemap-openstreetmap bookmarks draw-tools

# 交互式创建
python bundle_creator.py --interactive

# 生成JavaScript插件列表
python bundle_creator.py --generate-js
```

### 兼容性测试

```bash
# 打开兼容性测试页面
# 双击 test_compatibility.html
```

## 🔧 故障排除

### 包创建失败
1. 确保先运行了 `python build_compatible.py`
2. 检查插件名称是否正确
3. 查看控制台错误信息

### 安装后不工作
1. 检查是否在 `intel.ingress.com` 域名
2. 按F12查看控制台是否有错误
3. 确认兼容模式已启用

### 与其他脚本冲突
1. 检查控制台是否显示兼容模式
2. 尝试禁用其他可能冲突的脚本
3. 重新创建和安装包

## 📈 使用统计

- **总插件数**：69个官方插件
- **预定义包**：6种不同用途的包
- **支持的管理器**：Tampermonkey、Violentmonkey、Greasemonkey
- **兼容性**：完全兼容，不干扰其他脚本

## 🎉 优势总结

| 特性 | 原版IITC | 修改版IITC |
|------|----------|------------|
| 插件数量 | 69个 | 69个 ✅ |
| 安装复杂度 | 需安装70个文件 | 只需1个文件 ✅ |
| 脚本管理器兼容 | ❌ 冲突 | ✅ 完美兼容 |
| 自定义选择 | ❌ 全部或无 | ✅ 灵活选择 |
| 可视化配置 | ❌ 无 | ✅ 友好界面 |
| 更新便利性 | ❌ 逐个更新 | ✅ 一键更新 |

## 🔮 下一步

安装完成后，你可以：

1. **探索功能**：在Intel地图上试用各种新功能
2. **自定义设置**：根据需要调整插件设置
3. **创建书签**：保存常用位置和Portal
4. **使用绘图工具**：规划你的Ingress策略
5. **查看统计**：分析区域AP和Portal数据

现在你拥有了一个功能完整、兼容性良好的IITC系统！🎊

---

**需要帮助？** 查看其他文档：
- `COMPATIBILITY_GUIDE.md` - 兼容性详细说明
- `BUNDLE_GUIDE.md` - 插件包详细指南
- `test_compatibility.html` - 兼容性测试工具