# IITC 兼容性指南

## 与其他用户脚本管理器共存

本修改版本的IITC已经过优化，可以与其他用户脚本管理器（如Tampermonkey、Violentmonkey、Greasemonkey等）和谐共存。

## 构建兼容版本

### 1. 使用兼容性构建

```bash
python build.py compatible
```

这将创建一个兼容性版本，使用 `pluginwrapper_compatible.py` 包装器。

### 2. 可用的构建选项

- `local`: 标准本地构建
- `dev`: 开发版本（带时间戳）
- `tmdev`: Tampermonkey开发版本（无注入）
- `compatible`: **新增** - 兼容性版本，与其他脚本管理器共存

## 兼容性特性

### 自动检测
- 自动检测已安装的用户脚本管理器
- 根据检测结果启用兼容模式
- 在控制台显示检测信息

### 命名空间隔离
- 使用 `window.IITC` 命名空间避免冲突
- 保持向后兼容性
- 不干扰其他脚本的全局变量

### 智能注入
- 优先使用 `unsafeWindow.eval()` 在用户脚本管理器环境中
- 降级到脚本标签注入作为备选方案
- 注入后自动清理脚本标签

## 使用方法

### 1. 构建兼容版本
```bash
cd ingress-intel-total-conversion
python build.py compatible
```

### 2. 安装生成的脚本
构建完成后，在 `build/compatible/` 目录中找到：
- `total-conversion-build.user.js` - 主IITC脚本
- `plugins/*.user.js` - 各种插件

### 3. 验证兼容性
打开浏览器控制台，应该看到类似信息：
```
IITC: Detected userscript managers: Tampermonkey
IITC: Enabling compatibility mode
```

## 配置选项

### 手动启用/禁用兼容模式
在浏览器控制台中执行：

```javascript
// 启用兼容模式
window.iitcCompatibilityMode = true;
localStorage.setItem('iitc-compatibility-mode', 'true');

// 禁用兼容模式
window.iitcCompatibilityMode = false;
localStorage.setItem('iitc-compatibility-mode', 'false');
```

### 检查当前状态
```javascript
console.log('兼容模式:', window.iitcCompatibilityMode);
console.log('检测到的管理器:', window.IITC.detectedManagers);
```

## 故障排除

### 如果IITC仍然干扰其他脚本
1. 确保使用 `compatible` 构建版本
2. 检查控制台是否显示兼容模式已启用
3. 尝试手动设置兼容模式（见上方配置选项）

### 如果插件无法加载
1. 检查插件是否使用了兼容的包装器
2. 确保插件文件也是用 `compatible` 构建生成的
3. 查看控制台错误信息

### 清除缓存设置
```javascript
localStorage.removeItem('iitc-compatibility-mode');
localStorage.removeItem('iitc-detected-managers');
location.reload();
```

## 技术细节

### 修改的文件
- `pluginwrapper.py` - 改进的注入逻辑
- `pluginwrapper_compatible.py` - 新的兼容性包装器
- `buildsettings.py` - 添加兼容性构建选项
- `core/code/boot.js` - 增强的插件管理
- `core/total-conversion-build.js` - 集成兼容性检查
- `compatibility_check.js` - 新的兼容性检测脚本

### 兼容性原理
1. **检测阶段**: 自动检测其他用户脚本管理器
2. **隔离阶段**: 创建独立的IITC命名空间
3. **注入阶段**: 使用兼容的注入方法
4. **运行阶段**: 在隔离环境中运行，不干扰其他脚本

这样修改后，IITC将能够与其他用户脚本管理器和谐共存，不会接管或干扰其他JS脚本的安装和管理。