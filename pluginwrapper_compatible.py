# Compatible plugin wrapper for coexistence with other userscript managers
# This version is designed to work alongside Tampermonkey, Violentmonkey, etc.

start = """
function wrapper(plugin_info) {
// Namespace isolation - use IITC prefix to avoid conflicts
if(typeof window.IITC === 'undefined') window.IITC = {};
if(typeof window.IITC.plugin !== 'function') window.IITC.plugin = function() {};

// Use IITC-specific plugin framework instead of global
window.plugin = window.IITC.plugin;

//PLUGIN AUTHORS: writing a plugin outside of the IITC build environment? if so, delete these lines!!
//(leaving them in place might break the 'About IITC' page or break update checks)
plugin_info.buildName = '@build_name@';
plugin_info.dateTimeVersion = '@build_date@';
plugin_info.pluginId = '@plugin_id@';
//END PLUGIN AUTHORS NOTE

"""

setup = """
setup.info = plugin_info; //add the script info data to the function as a property
if (typeof changelog !== 'undefined') setup.info.changelog = changelog;

// Use IITC-specific boot system
if(!window.IITC.bootPlugins) window.IITC.bootPlugins = [];
window.IITC.bootPlugins.push(setup);

// Maintain backward compatibility with global bootPlugins if needed
if(!window.bootPlugins) window.bootPlugins = [];
window.bootPlugins.push(setup);

// if IITC has already booted, immediately run the 'setup' function
if(window.iitcLoaded && typeof setup === 'function') setup();"""

end = """
} // wrapper end

// Compatible injection that respects other userscript managers
(function() {
    // Check if we're in a userscript manager context
    var isUserscriptContext = (typeof GM_info !== 'undefined') || 
                             (typeof GM !== 'undefined') || 
                             (typeof unsafeWindow !== 'undefined');
    
    var info = {};
    if (typeof GM_info !== 'undefined' && GM_info && GM_info.script) {
        info.script = { 
            version: GM_info.script.version, 
            name: GM_info.script.name, 
            description: GM_info.script.description 
        };
    }
    
    if (isUserscriptContext && typeof unsafeWindow !== 'undefined') {
        // We're in a userscript manager - use unsafeWindow for page context access
        try {
            unsafeWindow.eval('(' + wrapper.toString() + ')(' + JSON.stringify(info) + ');');
        } catch(e) {
            // Fallback to script injection if unsafeWindow.eval fails
            var script = document.createElement('script');
            script.textContent = '(' + wrapper.toString() + ')(' + JSON.stringify(info) + ');';
            (document.head || document.body || document.documentElement).appendChild(script);
            script.remove(); // Clean up
        }
    } else if (window.location.href.includes('intel.ingress.com')) {
        // Direct execution for page context or when not in userscript manager
        wrapper(info);
    } else {
        // Fallback injection method
        var script = document.createElement('script');
        script.textContent = '(' + wrapper.toString() + ')(' + JSON.stringify(info) + ');';
        (document.head || document.body || document.documentElement).appendChild(script);
        script.remove(); // Clean up
    }
})();

"""