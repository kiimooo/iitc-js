// IITC Compatibility Check and Configuration
// This script helps IITC coexist with other userscript managers

(function() {
    'use strict';
    
    // Detect other userscript managers
    var detectedManagers = [];
    
    if (typeof GM_info !== 'undefined' && GM_info.scriptHandler) {
        detectedManagers.push(GM_info.scriptHandler);
    }
    
    if (typeof GM !== 'undefined') {
        detectedManagers.push('GM API');
    }
    
    if (typeof unsafeWindow !== 'undefined') {
        detectedManagers.push('Userscript Manager');
    }
    
    // Check for Tampermonkey
    if (window.external && window.external.Tampermonkey) {
        detectedManagers.push('Tampermonkey');
    }
    
    // Check for Violentmonkey
    if (window.VM) {
        detectedManagers.push('Violentmonkey');
    }
    
    // Check for Greasemonkey
    if (window.GM_info && window.GM_info.scriptHandler === 'Greasemonkey') {
        detectedManagers.push('Greasemonkey');
    }
    
    // Set compatibility mode if other managers detected
    if (detectedManagers.length > 0) {
        console.log('IITC: Detected userscript managers:', detectedManagers.join(', '));
        console.log('IITC: Enabling compatibility mode');
        window.iitcCompatibilityMode = true;
        
        // Create isolated namespace for IITC
        if (typeof window.IITC === 'undefined') {
            window.IITC = {
                isolated: true,
                detectedManagers: detectedManagers,
                bootPlugins: []
            };
        }
        
        // Prevent IITC from overriding global plugin system
        window.iitcPreventGlobalOverride = true;
    } else {
        console.log('IITC: No conflicting userscript managers detected');
        window.iitcCompatibilityMode = false;
    }
    
    // Add compatibility settings to localStorage
    try {
        localStorage.setItem('iitc-compatibility-mode', window.iitcCompatibilityMode.toString());
        localStorage.setItem('iitc-detected-managers', JSON.stringify(detectedManagers));
    } catch(e) {
        console.warn('IITC: Could not save compatibility settings to localStorage');
    }
    
})();