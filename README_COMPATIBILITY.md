# IITC 兼容性修改版本

## 🎯 解决的问题

原版IITC会强制接管浏览器的脚本管理系统，导致与其他用户脚本管理器（如Tampermonkey、Violentmonkey等）冲突。本修改版本解决了这个问题，让IITC能够与其他插件管理器和谐共存。

## ✨ 主要改进

### 1. 智能环境检测
- 自动检测已安装的用户脚本管理器
- 根据环境自动启用兼容模式
- 支持 Tampermonkey、Violentmonkey、Greasemonkey 等

### 2. 命名空间隔离
- 使用 `window.IITC` 独立命名空间
- 避免污染全局 `window.plugin` 对象
- 保持向后兼容性

### 3. 兼容的脚本注入
- 优先使用 `unsafeWindow.eval()` 方法
- 智能降级到脚本标签注入
- 注入后自动清理，避免DOM污染

### 4. 增强的插件管理
- 支持IITC专用和全局插件系统并存
- 智能合并插件列表，避免重复加载
- 保持插件优先级系统

## 🚀 快速开始

### 方法一：使用插件包（推荐）

**只需安装一个文件，包含主脚本和所有选定插件！**

```bash
# 创建基础包（包含6个常用插件）
python create_bundle.py

# 或者使用可视化选择器
# 双击打开 bundle_selector.html
```

生成的包文件位于 `bundles/` 目录，只需将 `.user.js` 文件拖拽到Chrome即可。

### 方法二：分别安装（传统方式）

```bash
# 构建兼容版本
python build_compatible.py
```

然后分别安装：
- **主脚本**: `build/compatible/total-conversion-build.user.js`
- **插件**: `build/compatible/plugins/*.user.js`

### 3. 验证安装

1. 打开 [Intel 地图](https://intel.ingress.com)
2. 按 F12 打开开发者工具
3. 查看控制台，应该看到类似信息：

```
IITC: Detected userscript managers: Tampermonkey
IITC: Enabling compatibility mode
```

## 🔧 配置选项

### 手动控制兼容模式

```javascript
// 在控制台中执行

// 启用兼容模式
window.iitcCompatibilityMode = true;
localStorage.setItem('iitc-compatibility-mode', 'true');

// 禁用兼容模式  
window.iitcCompatibilityMode = false;
localStorage.setItem('iitc-compatibility-mode', 'false');

// 重新加载页面使设置生效
location.reload();
```

### 检查当前状态

```javascript
// 查看兼容模式状态
console.log('兼容模式:', window.iitcCompatibilityMode);

// 查看检测到的管理器
console.log('检测到的管理器:', window.IITC?.detectedManagers);

// 查看IITC命名空间
console.log('IITC对象:', window.IITC);
```

## 🧪 测试兼容性

打开 `test_compatibility.html` 文件在浏览器中测试：

1. 环境检测功能
2. 兼容性状态检查  
3. 命名空间隔离测试
4. 不同环境模拟

## 📁 文件结构

```
ingress-intel-total-conversion/
├── pluginwrapper_compatible.py     # 兼容性包装器
├── compatibility_check.js          # 兼容性检测脚本
├── build_compatible.py            # 快速构建脚本
├── test_compatibility.html        # 兼容性测试页面
├── COMPATIBILITY_GUIDE.md         # 详细指南
├── README_COMPATIBILITY.md        # 本文件
└── build/compatible/              # 构建输出目录
    ├── total-conversion-build.user.js
    └── plugins/
        ├── plugin1.user.js
        ├── plugin2.user.js
        └── ...
```

## 🔍 技术细节

### 修改的核心文件

1. **pluginwrapper.py** - 改进注入逻辑，增加兼容性检查
2. **pluginwrapper_compatible.py** - 全新兼容性包装器
3. **core/code/boot.js** - 增强插件管理系统
4. **core/total-conversion-build.js** - 集成兼容性检查
5. **buildsettings.py** - 添加兼容性构建选项

### 兼容性工作原理

1. **检测阶段**: 扫描常见的用户脚本管理器API
2. **隔离阶段**: 创建 `window.IITC` 命名空间
3. **注入阶段**: 使用兼容的方法注入代码到页面上下文
4. **运行阶段**: 在隔离环境中运行，不干扰其他脚本

## ❓ 故障排除

### IITC无法加载
- 确保使用 `compatible` 构建版本
- 检查控制台是否有错误信息
- 尝试禁用其他可能冲突的扩展

### 插件不工作
- 确保插件文件也是用兼容构建生成的
- 检查插件是否正确安装
- 查看控制台的插件加载信息

### 仍然有冲突
- 手动启用兼容模式（见配置选项）
- 检查是否有其他IITC版本同时运行
- 清除浏览器缓存和localStorage

### 重置所有设置

```javascript
// 清除所有IITC相关设置
localStorage.removeItem('iitc-compatibility-mode');
localStorage.removeItem('iitc-detected-managers');
delete window.IITC;
delete window.iitcCompatibilityMode;
location.reload();
```

## 🤝 贡献

如果你发现兼容性问题或有改进建议，欢迎：

1. 提交 Issue 描述问题
2. 提供详细的环境信息（浏览器、用户脚本管理器版本等）
3. 如果可能，提供重现步骤

## 📄 许可证

本修改版本遵循原IITC项目的ISC许可证。

---

**现在你可以安心使用IITC，而不用担心它会干扰你的其他用户脚本了！** 🎉