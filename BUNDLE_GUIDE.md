# IITC 插件包使用指南

## 🎯 什么是插件包？

插件包将IITC主脚本和多个插件合并成一个 `.user.js` 文件，这样你只需要在Tampermonkey中安装一个脚本，就能获得完整的IITC功能，而不需要安装几十个单独的脚本文件。

## 🚀 快速开始

### 1. 创建插件包

#### 方法一：使用可视化选择器（推荐）
1. 双击打开 `bundle_selector.html`
2. 选择预定义包或创建自定义包
3. 点击"创建插件包"

#### 方法二：使用命令行
```bash
# 创建基础包
python create_bundle.py

# 或者直接指定包类型
python bundle_creator.py --bundle essential
```

### 2. 安装包文件
1. 在 `bundles/` 目录找到生成的 `.user.js` 文件
2. 将文件拖拽到Chrome浏览器窗口
3. 在Tampermonkey弹出的对话框中点击"安装"
4. 完成！只需这一个文件就包含了所有功能

## 📦 预定义包类型

### 🎯 基础包 (essential)
**适合新手用户**
- 包含6个最常用插件
- 文件大小适中
- 功能覆盖日常使用需求

**包含插件：**
- OpenStreetMap地图
- 书签功能
- 绘图工具
- 图层计数
- Portal等级显示

### 📦 完整包 (full)
**适合高级用户**
- 包含15个实用插件
- 功能最全面
- 文件较大但功能强大

**包含插件：**
- 所有基础包插件
- Google灰色地图
- Portal名称显示
- 玩家追踪
- 数据同步
- 钥匙管理
- Portal详细信息
- 共振器显示
- 等级高亮
- Portal统计

### 🗺️ 地图增强包 (mapping)
**专注地图功能**
- 包含9个地图相关插件
- 适合注重地图显示的用户

**包含插件：**
- 多种地图图层
- 绘图工具
- Portal信息显示
- 距离计算

### 📊 分析包 (analysis)
**专注数据分析**
- 包含8个分析统计插件
- 适合数据分析爱好者

**包含插件：**
- 书签管理
- Portal统计
- 玩家追踪
- 数据分析工具

## 🔧 自定义包

如果预定义包不满足需求，可以创建自定义包：

### 使用可视化选择器
1. 打开 `bundle_selector.html`
2. 切换到"自定义包"标签
3. 选择需要的插件
4. 点击"创建插件包"

### 使用命令行
```bash
# 指定插件列表
python bundle_creator.py --plugins basemap-openstreetmap bookmarks draw-tools

# 交互式选择
python bundle_creator.py --interactive
```

## 📋 命令行选项

```bash
# 创建预定义包
python bundle_creator.py --bundle essential
python bundle_creator.py --bundle full
python bundle_creator.py --bundle mapping
python bundle_creator.py --bundle analysis

# 创建自定义包
python bundle_creator.py --plugins plugin1 plugin2 plugin3

# 指定输出目录
python bundle_creator.py --bundle essential --output /path/to/output

# 列出所有可用插件
python bundle_creator.py --list

# 交互式模式
python bundle_creator.py --interactive
```

## 🔍 包文件结构

生成的包文件包含：

1. **元数据块**：包含脚本信息和安装配置
2. **主脚本代码**：IITC核心功能
3. **插件代码**：所有选定插件的代码
4. **兼容性代码**：确保与其他脚本管理器共存

## 📁 文件位置

```
ingress-intel-total-conversion/
├── bundles/                          # 生成的包文件
│   ├── iitc-essential-bundle.user.js
│   ├── iitc-full-bundle.user.js
│   └── iitc-custom-bundle.user.js
├── bundle_selector.html             # 可视化选择器
├── create_bundle.py                 # 快速创建脚本
└── bundle_creator.py               # 核心打包工具
```

## 🛠️ 故障排除

### 包创建失败
1. **检查构建状态**：确保先运行了 `python build_compatible.py`
2. **检查插件名称**：确保插件名称正确（不含.user.js后缀）
3. **查看错误信息**：注意控制台输出的错误信息

### 包安装失败
1. **检查文件完整性**：确保 `.user.js` 文件没有损坏
2. **检查Tampermonkey**：确保Tampermonkey正常工作
3. **清除缓存**：尝试清除浏览器缓存后重新安装

### 功能不正常
1. **检查控制台**：按F12查看是否有错误信息
2. **检查兼容模式**：确保兼容模式已启用
3. **重新创建包**：尝试重新创建和安装包

## 🔄 更新包

当IITC或插件有更新时：

1. 重新构建兼容版本：`python build_compatible.py`
2. 重新创建包：`python create_bundle.py`
3. 在Tampermonkey中删除旧版本
4. 安装新的包文件

## 💡 使用技巧

1. **选择合适的包**：新手推荐基础包，高级用户可选完整包
2. **定期更新**：关注IITC更新，及时重新创建包
3. **备份设置**：重要的书签和设置记得备份
4. **测试功能**：安装后测试主要功能是否正常

## 🎉 优势总结

- ✅ **简化安装**：只需安装一个文件
- ✅ **减少管理**：不需要管理几十个单独脚本
- ✅ **提高性能**：减少脚本加载时间
- ✅ **保持兼容**：与其他用户脚本管理器共存
- ✅ **易于更新**：统一更新所有功能

现在你可以享受更简单的IITC安装和管理体验了！🚀