# Chrome 安装指南

## 📋 安装步骤

### 1. 安装用户脚本管理器

#### 方法一：Tampermonkey（推荐）
1. 打开 Chrome 浏览器
2. 访问 [Tampermonkey Chrome扩展页面](https://chrome.google.com/webstore/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo)
3. 点击 "添加至Chrome"
4. 在弹出对话框中点击 "添加扩展程序"

#### 方法二：Violentmonkey（开源替代）
1. 访问 [Violentmonkey Chrome扩展页面](https://chrome.google.com/webstore/detail/violentmonkey/jinjaccalgkegednnccohejagnlnfdag)
2. 点击 "添加至Chrome"

### 2. 安装IITC主脚本

1. **找到主脚本文件**
   - 文件位置：`build/compatible/total-conversion-build.user.js`

2. **安装方法一：直接拖拽**
   - 在文件管理器中找到 `total-conversion-build.user.js`
   - 直接拖拽到Chrome浏览器窗口中
   - Tampermonkey会自动检测并询问是否安装

3. **安装方法二：通过Tampermonkey面板**
   - 点击Chrome工具栏中的Tampermonkey图标
   - 选择 "管理面板"
   - 点击 "+" 号创建新脚本
   - 删除默认内容，复制粘贴 `total-conversion-build.user.js` 的内容
   - 按 Ctrl+S 保存

### 3. 安装IITC插件（可选）

IITC有69个插件可供选择，在 `build/compatible/plugins/` 目录中：

#### 推荐的基础插件：
- `basemap-openstreetmap.user.js` - OpenStreetMap地图
- `bookmarks.user.js` - 书签功能
- `draw-tools.user.js` - 绘图工具
- `layer-count.user.js` - 图层计数
- `portal-level-numbers.user.js` - 显示Portal等级
- `show-linked-portals.user.js` - 显示连接的Portal

#### 安装插件：
1. 选择你需要的插件文件
2. 使用与主脚本相同的方法安装（拖拽或通过Tampermonkey面板）

### 4. 验证安装

1. **打开Intel地图**
   - 访问 [https://intel.ingress.com](https://intel.ingress.com)
   - 登录你的Ingress账号

2. **检查IITC是否工作**
   - 按 F12 打开开发者工具
   - 切换到 "Console" 标签
   - 应该看到类似信息：
   ```
   IITC: Detected userscript managers: Tampermonkey
   IITC: Enabling compatibility mode
   loading done, booting. Built: 2025-08-20-101433
   ```

3. **检查界面变化**
   - 地图界面应该有明显变化
   - 左侧应该出现IITC工具栏
   - 地图加载速度应该更快

## 🔧 管理已安装的脚本

### 查看已安装的脚本
1. 点击Tampermonkey图标
2. 选择 "管理面板"
3. 可以看到所有已安装的脚本列表

### 启用/禁用脚本
- 在管理面板中，点击脚本名称前的开关即可启用/禁用

### 更新脚本
- 如果脚本有更新，Tampermonkey会自动检测
- 也可以手动点击 "检查更新"

## 🛠️ 故障排除

### IITC没有加载
1. **检查脚本是否启用**
   - 打开Tampermonkey管理面板
   - 确保IITC脚本开关是开启状态

2. **检查网站匹配**
   - 确保你在 `intel.ingress.com` 域名下
   - 不是 `ingress.com/intel`

3. **清除缓存**
   - 按 Ctrl+Shift+Delete 清除浏览器缓存
   - 或者按 Ctrl+F5 强制刷新页面

### 插件不工作
1. **检查插件安装**
   - 确保插件脚本也已正确安装
   - 检查插件是否启用

2. **检查依赖关系**
   - 某些插件需要主IITC脚本先加载
   - 确保主脚本正常工作

### 与其他扩展冲突
1. **禁用可能冲突的扩展**
   - 临时禁用其他可能影响页面的扩展
   - 逐个测试找出冲突源

2. **检查兼容模式**
   - 在控制台执行：`console.log(window.iitcCompatibilityMode)`
   - 应该显示 `true`

## 📱 移动设备使用

### Android Chrome
- 安装 Tampermonkey 移动版
- 按照相同步骤安装脚本
- 注意移动版界面可能有所不同

### iOS Safari
- 需要使用专门的iOS应用
- 或者使用支持用户脚本的浏览器如 Userscripts

## 🔄 卸载IITC

如果需要卸载：

1. **卸载脚本**
   - 打开Tampermonkey管理面板
   - 点击要删除的脚本后的垃圾桶图标
   - 确认删除

2. **清理设置**
   - 按 F12 打开控制台
   - 执行以下代码清理设置：
   ```javascript
   localStorage.removeItem('iitc-compatibility-mode');
   localStorage.removeItem('iitc-detected-managers');
   // 清理其他IITC相关设置
   Object.keys(localStorage).forEach(key => {
       if (key.includes('iitc') || key.includes('IITC')) {
           localStorage.removeItem(key);
       }
   });
   ```

## 🎯 使用技巧

1. **快捷键**
   - 大多数IITC功能都有快捷键
   - 查看帮助文档了解具体快捷键

2. **插件推荐**
   - 根据你的游戏风格选择合适的插件
   - 不要安装太多插件，可能影响性能

3. **定期更新**
   - 关注IITC更新，获取新功能和bug修复
   - 重新构建并安装新版本

---

现在你就可以在Chrome中享受增强的Ingress Intel地图体验了！🎉