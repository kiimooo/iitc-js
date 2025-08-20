// 自动生成的插件列表
const AVAILABLE_PLUGINS = [
    { 
        id: 'cache-portals-on-map', 
        name: 'Cache viewed portals on map', 
        description: 'Cache the details of recently viewed portals and use this to populate the map when possible', 
        category: 'Cache' 
    },
    { 
        id: 'bookmarks', 
        name: 'Bookmarks for maps and portals', 
        description: 'Save your favorite Maps and Portals and move the intel map with a click. Works with sync. Supports Multi-Project-Extension', 
        category: 'Controls' 
    },
    { 
        id: 'minimap', 
        name: 'Mini map', 
        description: 'Show a mini map on the corner of the map.', 
        category: 'Controls' 
    },
    { 
        id: 'multi-projects-extension', 
        name: 'Multi Projects Extension', 
        description: 'Create separated projects in some plugins.', 
        category: 'Controls' 
    },
    { 
        id: 'pan-control', 
        name: 'Pan control', 
        description: 'Show a panning control on the map.', 
        category: 'Controls' 
    },
    { 
        id: 'scale-bar', 
        name: 'Scale bar', 
        description: 'Show scale bar on the map.', 
        category: 'Controls' 
    },
    { 
        id: 'zoom-slider', 
        name: 'Zoom slider', 
        description: 'Show a zoom slider on the map instead of the zoom buttons.', 
        category: 'Controls' 
    },
    { 
        id: 'debug-console', 
        name: 'Debug console tab', 
        description: 'Add a debug console tab', 
        category: 'Debug' 
    },
    { 
        id: 'cross-links', 
        name: 'Cross links', 
        description: 'Checks for existing links that cross planned links. Requires draw-tools plugin.', 
        category: 'Draw' 
    },
    { 
        id: 'done-links', 
        name: 'Done links', 
        description: 'A companion to the Cross Links plugin. Highlights any links that match existing draw-tools line/polygon edges', 
        category: 'Draw' 
    },
    { 
        id: 'draw-tools', 
        name: 'Draw tools', 
        description: 'Allow drawing things onto the current map so you may plan your next move. Supports Multi-Project-Extension.', 
        category: 'Draw' 
    },
    { 
        id: 'fly-links', 
        name: 'Fly Links', 
        description: 'Calculate how to link the portals to create the largest tidy set of nested fields. Enable from the layer chooser.', 
        category: 'Draw' 
    },
    { 
        id: 'tidy-links', 
        name: 'Tidy Links', 
        description: 'Calculate how to link the portals to create a reasonably tidy set of links/fields. Enable from the layer chooser. (former `Max Links`)', 
        category: 'Draw' 
    },
    { 
        id: 'highlight-hide-team', 
        name: 'Hide portal ownership', 
        description: 'Show all portals as neutral, as if uncaptured. Great for creating plans.', 
        category: 'Highlighter' 
    },
    { 
        id: 'highlight-high-level', 
        name: 'Highlight high level portals', 
        description: 'Use the portal fill color to denote high level portals: Purple L8, Red L7, Orange L6', 
        category: 'Highlighter' 
    },
    { 
        id: 'highlight-forgotten', 
        name: 'Highlight inactive portals', 
        description: 'Use the portal fill color to denote if the portal is unclaimed with no recent activity.', 
        category: 'Highlighter' 
    },
    { 
        id: 'highlight-moved-portals', 
        name: 'Highlight moved portals', 
        description: 'Highlights portals with links with different location data', 
        category: 'Highlighter' 
    },
    { 
        id: 'highlight-weakness', 
        name: 'Highlight portal weakness', 
        description: 'Use the fill color of the portals to denote if the portal is weak. Stronger red indicates recharge required, missing resonators, or both.', 
        category: 'Highlighter' 
    },
    { 
        id: 'highlight-portal-history', 
        name: 'Highlight portals based on history', 
        description: 'Use the portal fill color to denote the portal has been visited, captured, scout controlled', 
        category: 'Highlighter' 
    },
    { 
        id: 'highlight-level-color', 
        name: 'Highlight portals by level color', 
        description: 'Use the portal fill color to denote the portal level by using the game level colors.', 
        category: 'Highlighter' 
    },
    { 
        id: 'highlight-portals-my-level', 
        name: 'Highlight portals by my level', 
        description: 'Use the portal fill color to denote if the portal is either at and above, or at and below your level.', 
        category: 'Highlighter' 
    },
    { 
        id: 'highlight-missing-resonators', 
        name: 'Highlight portals missing resonators', 
        description: 'Use the portal fill color to denote if the portal is missing resonators.', 
        category: 'Highlighter' 
    },
    { 
        id: 'highlight-needs-recharge', 
        name: 'Highlight portals that need recharging', 
        description: 'Use the portal fill color to denote if the portal needs recharging and how much.', 
        category: 'Highlighter' 
    },
    { 
        id: 'highlight-ornaments', 
        name: 'Highlight portals with ornaments', 
        description: 'Use the portal fill color to denote portals with additional \'ornament\' markers.', 
        category: 'Highlighter' 
    },
    { 
        id: 'ap-stats', 
        name: 'Available AP statistics', 
        description: 'Displays the per-team AP gains available in the current view.', 
        category: 'Info' 
    },
    { 
        id: 'layer-count', 
        name: 'Layer count', 
        description: 'Allow users to count nested fields', 
        category: 'Info' 
    },
    { 
        id: 'scoreboard', 
        name: 'Localized scoreboard', 
        description: 'Display a scoreboard about all visible portals with statistics about both teams,like average portal level,link & field counts etc.', 
        category: 'Info' 
    },
    { 
        id: 'missions', 
        name: 'Missions', 
        description: 'View missions. Marking progress on waypoints/missions basis. Showing mission paths on the map.', 
        category: 'Info' 
    },
    { 
        id: 'player-level-guess', 
        name: 'Player level guess', 
        description: 'Try to determine player levels from the data available in the current view.', 
        category: 'Info' 
    },
    { 
        id: 'portal-counts', 
        name: 'Portal count', 
        description: 'Display a list of all localized portals by level and faction.', 
        category: 'Info' 
    },
    { 
        id: 'portals-list', 
        name: 'Portals list', 
        description: 'Display a sortable list of all visible portals with full details about the team, resonators, links, etc.', 
        category: 'Info' 
    },
    { 
        id: 'score-cycle-times', 
        name: 'Scoring cycle / checkpoint times', 
        description: 'Show the times used for the septicycle and checkpoints for regional scoreboards.', 
        category: 'Info' 
    },
    { 
        id: 'farms-find', 
        name: 'Find farms on map', 
        description: 'Show farms by minimum level', 
        category: 'Layer' 
    },
    { 
        id: 'hide-portal-levels', 
        name: 'Hide portal levels', 
        description: 'Replace all levels with single layerChooser\'s entry; reverting on longclick', 
        category: 'Layer' 
    },
    { 
        id: 'regions', 
        name: 'Ingress scoring regions', 
        description: 'Show the regional scoring cells grid on the map', 
        category: 'Layer' 
    },
    { 
        id: 'keys-on-map', 
        name: 'Keys on map', 
        description: 'Show the manually entered key counts from the \'keys\' plugin on the map.', 
        category: 'Layer' 
    },
    { 
        id: 'links-to-moved-portals', 
        name: 'Links to moved portals', 
        description: 'Show links to portals with different location data', 
        category: 'Layer' 
    },
    { 
        id: 'machina-tracker', 
        name: 'Machina tracker', 
        description: 'Show locations of Machina activities', 
        category: 'Layer' 
    },
    { 
        id: 'ornament-icons', 
        name: 'Ornament icons basic', 
        description: 'Add own icons and names for ornaments', 
        category: 'Layer' 
    },
    { 
        id: 'ornament-icons-extended', 
        name: 'Ornament icons extended', 
        description: 'Additonal icons and names for beacons', 
        category: 'Layer' 
    },
    { 
        id: 'overlay-kml', 
        name: 'Overlay KML / GPX / GeoJSON', 
        description: 'Allow users to overlay their own KML / GPX / GeoJSON files on top of IITC.', 
        category: 'Layer' 
    },
    { 
        id: 'player-activity-tracker', 
        name: 'Player activity tracker', 
        description: 'Draw trails for the path a user took onto the map based on status messages in COMMs. Uses up to three hours of data. Does not request chat data on its own, even if that would be useful.', 
        category: 'Layer' 
    },
    { 
        id: 'portal-level-numbers', 
        name: 'Portal Level Numbers', 
        description: 'Show portal level numbers on map.', 
        category: 'Layer' 
    },
    { 
        id: 'portal-names', 
        name: 'Portal Names', 
        description: 'Show portal names on the map.', 
        category: 'Layer' 
    },
    { 
        id: 'remove-extra-layers', 
        name: 'Remove extra layers', 
        description: 'Remove \'Artifacts\', \'Beacons\' and \'Frackers\' from layerChooser (still keeping them on map)', 
        category: 'Layer' 
    },
    { 
        id: 'wayfarer-range', 
        name: 'Wayfarer portal submission range', 
        description: 'Add a 20m range around portals, to aid Wayfarer portals submissions', 
        category: 'Layer' 
    },
    { 
        id: 'zaprange', 
        name: 'Zaprange', 
        description: 'Shows the maximum range of attack by the portals.', 
        category: 'Layer' 
    },
    { 
        id: 'basemap-bing', 
        name: 'Bing maps', 
        description: 'Add the bing.com map layers.', 
        category: 'Map Tiles' 
    },
    { 
        id: 'basemap-blank', 
        name: 'Blank map', 
        description: 'Add a blank map layer - no roads or other features.', 
        category: 'Map Tiles' 
    },
    { 
        id: 'basemap-gaode', 
        name: 'Gaode (高德地图) / AutoNavi map', 
        description: 'Map layers from AutoNavi / Gaode (高德地图)', 
        category: 'Map Tiles' 
    },
    { 
        id: 'basemap-google-gray', 
        name: 'Gray Google map', 
        description: 'Add a simplified gray Version of Google map tiles as an optional layer.', 
        category: 'Map Tiles' 
    },
    { 
        id: 'basemap-kartverket', 
        name: 'Kartverket.no maps (Norway)', 
        description: 'Add Kartverket.no map layers.', 
        category: 'Map Tiles' 
    },
    { 
        id: 'basemap-openstreetmap', 
        name: 'OpenStreetMap.org map', 
        description: 'Add the native OpenStreetMap.org map tiles as an optional layer.', 
        category: 'Map Tiles' 
    },
    { 
        id: 'basemap-stamen', 
        name: 'Stamen.com map layers', 
        description: 'Add the \'Toner\' and \'Watercolor\' map layers from maps.stamen.com.', 
        category: 'Map Tiles' 
    },
    { 
        id: 'basemap-yandex', 
        name: 'Yandex maps', 
        description: 'Add Yandex.com (Russian/Русский) map layers', 
        category: 'Map Tiles' 
    },
    { 
        id: 'keys', 
        name: 'Keys', 
        description: 'Allow manual entry of key counts for each portal. Use the \'keys-on-map\' plugin to show the numbers on the map, and \'sync\' to share between multiple browsers or desktop/mobile.', 
        category: 'Misc' 
    },
    { 
        id: 'machina-tools', 
        name: 'Machina Tools', 
        description: 'Machina investigation tools - 2 new layers to see possible Machina spread and portal detail links to display Machina cluster information and to navigate to parent or seed Machina portal', 
        category: 'Misc' 
    },
    { 
        id: 'privacy-view', 
        name: 'Privacy view on Intel', 
        description: 'Hide info from intel which shouldn\'t leak to players of the other faction.', 
        category: 'Misc' 
    },
    { 
        id: 'sync', 
        name: 'Sync', 
        description: 'Sync data between clients via Google Drive API. Only syncs data from specific plugins (currently: Keys, Bookmarks, Uniques). Sign in via the \'Sync\' link. Data is synchronized every 3 minutes.', 
        category: 'Misc' 
    },
    { 
        id: 'uniques', 
        name: 'Uniques', 
        description: 'Allow manual entry of portals visited/captured. Use the \'highlighter-uniques\' plugin to show the uniques on the map, and \'sync\' to share between multiple browsers or desktop/mobile. It will try and guess which portals you have captured from COMM/portal details, but this will not catch every case.', 
        category: 'Misc' 
    },
    { 
        id: 'debug-raw-portal-data', 
        name: 'Debug: Raw portal JSON data', 
        description: 'Developer debugging aid: Add a link to the portal details to show the raw data of a portal.', 
        category: 'Portal Info' 
    },
    { 
        id: 'distance-to-portal', 
        name: 'Distance to portal', 
        description: 'Allows your current location to be set manually, then shows the distance to the selected portal. Useful when managing portal keys.', 
        category: 'Portal Info' 
    },
    { 
        id: 'linked-portals-show', 
        name: 'Linked portals', 
        description: 'Try to show the linked portals (image, name and link direction) in portal detail view and jump to linked portal on click.  Some details may not be available if the linked portal is not in the current view.', 
        category: 'Portal Info' 
    },
    { 
        id: 'reso-energy-pct', 
        name: 'Reso energy % in portal details', 
        description: 'Show resonator energy percentage on resonator energy bar in portal details panel.', 
        category: 'Portal Info' 
    },
    { 
        id: 'link-show-direction', 
        name: 'Direction of links on map', 
        description: 'Show the direction of links on the map by adding short dashes to the line at the origin portal.', 
        category: 'Tweaks' 
    },
    { 
        id: 'scroll-wheel-zoom-disable', 
        name: 'Disable mouse wheel zoom', 
        description: 'Disable the use of mouse wheel to zoom. The map zoom controls or keyboard are still available.', 
        category: 'Tweaks' 
    },
    { 
        id: 'fix-china-map-offset', 
        name: 'Fix maps offsets in China', 
        description: 'Show correct maps for China user by applying offset tweaks.', 
        category: 'Tweaks' 
    },
    { 
        id: 'periodic-refresh', 
        name: 'Periodic refresh', 
        description: 'For use for unattended display screens only, this plugin causes idle mode to be left once per hour.', 
        category: 'Tweaks' 
    },
    { 
        id: 'user-location', 
        name: 'User Location', 
        description: 'Show user location marker on map', 
        category: 'Tweaks' 
    },
];

// 按类别分组的插件
const PLUGINS_BY_CATEGORY = {};
AVAILABLE_PLUGINS.forEach(plugin => {
    if (!PLUGINS_BY_CATEGORY[plugin.category]) {
        PLUGINS_BY_CATEGORY[plugin.category] = [];
    }
    PLUGINS_BY_CATEGORY[plugin.category].push(plugin);
});
