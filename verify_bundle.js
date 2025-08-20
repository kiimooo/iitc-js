// IITC Bundle 验证脚本
// 在浏览器控制台中运行此脚本来验证插件是否正确加载

console.log('🔍 IITC Bundle 验证开始...');

// 检查基本环境
console.log('📋 环境检查:');
console.log('- window.IITC:', typeof window.IITC);
console.log('- window.bootPlugins:', Array.isArray(window.bootPlugins) ? `数组(${window.bootPlugins.length}项)` : typeof window.bootPlugins);
console.log('- window.IITC.bootPlugins:', window.IITC && Array.isArray(window.IITC.bootPlugins) ? `数组(${window.IITC.bootPlugins.length}项)` : 'undefined');

// 检查插件注册
if (window.bootPlugins && window.bootPlugins.length > 0) {
    console.log('\n📦 已注册的插件 (bootPlugins):');
    window.bootPlugins.forEach((plugin, index) => {
        const info = plugin.info || {};
        console.log(`  [${index}] ${info.pluginId || 'unknown'} - ${info.script?.name || 'no name'}`);
    });
} else {
    console.log('❌ 没有找到已注册的插件 (bootPlugins)');
}

if (window.IITC && window.IITC.bootPlugins && window.IITC.bootPlugins.length > 0) {
    console.log('\n📦 已注册的插件 (IITC.bootPlugins):');
    window.IITC.bootPlugins.forEach((plugin, index) => {
        const info = plugin.info || {};
        console.log(`  [${index}] ${info.pluginId || 'unknown'} - ${info.script?.name || 'no name'}`);
    });
} else {
    console.log('❌ 没有找到已注册的插件 (IITC.bootPlugins)');
}

// 检查插件命名空间
if (window.plugin && typeof window.plugin === 'object') {
    const pluginKeys = Object.keys(window.plugin).filter(key => typeof window.plugin[key] === 'object');
    console.log('\n🔧 插件命名空间 (window.plugin):');
    console.log('  插件对象:', pluginKeys.join(', ') || '无');
} else {
    console.log('❌ window.plugin 未定义或不是对象');
}

if (window.IITC && window.IITC.plugin && typeof window.IITC.plugin === 'object') {
    const pluginKeys = Object.keys(window.IITC.plugin).filter(key => typeof window.IITC.plugin[key] === 'object');
    console.log('\n🔧 插件命名空间 (window.IITC.plugin):');
    console.log('  插件对象:', pluginKeys.join(', ') || '无');
}

// 检查预期插件
const expectedPlugins = ['bookmarks', 'draw-tools', 'layer-count', 'portal-level-numbers', 'portal-names'];
console.log('\n✅ 预期插件检查:');
expectedPlugins.forEach(pluginId => {
    const foundInBoot = window.bootPlugins && window.bootPlugins.some(p => 
        p.info && p.info.pluginId === pluginId
    );
    const foundInIITC = window.IITC && window.IITC.bootPlugins && window.IITC.bootPlugins.some(p => 
        p.info && p.info.pluginId === pluginId
    );
    const foundInNamespace = window.plugin && window.plugin[pluginId];
    const foundInIITCNamespace = window.IITC && window.IITC.plugin && window.IITC.plugin[pluginId];
    
    console.log(`  ${pluginId}: 注册=${foundInBoot || foundInIITC ? '✓' : '✗'} 命名空间=${foundInNamespace || foundInIITCNamespace ? '✓' : '✗'}`);
});

console.log('\n🎯 验证完成!');

// 返回验证结果
const result = {
    hasBootPlugins: window.bootPlugins && window.bootPlugins.length > 0,
    hasIITCBootPlugins: window.IITC && window.IITC.bootPlugins && window.IITC.bootPlugins.length > 0,
    pluginCount: (window.bootPlugins?.length || 0) + (window.IITC?.bootPlugins?.length || 0),
    expectedPluginsFound: expectedPlugins.filter(pluginId => {
        const foundInBoot = window.bootPlugins && window.bootPlugins.some(p => 
            p.info && p.info.pluginId === pluginId
        );
        const foundInIITC = window.IITC && window.IITC.bootPlugins && window.IITC.bootPlugins.some(p => 
            p.info && p.info.pluginId === pluginId
        );
        return foundInBoot || foundInIITC;
    })
};

console.log('📊 验证结果:', result);
return result;