# IITC Plugin Bundle Creation Tools

## Quick Start

### For Windows Users (Easiest)

**Double-click one of these files:**
- `创建插件包.bat` - Simple menu with direct bundle creation
- `create_bundle.bat` - Full-featured menu (English)

### For Command Line Users

```bash
# Interactive mode (recommended for beginners)
python interactive_bundle_creator.py

# Quick commands
python quick_bundle.py --bundle essential    # Create essential bundle
python quick_bundle.py --list-bundles        # List all predefined bundles
python quick_bundle.py --search "map"        # Search for plugins
```

## Available Bundles

| Bundle | Plugins | Description |
|--------|---------|-------------|
| **essential** | 6 | Basic functionality for new users |
| **full** | 18 | Complete feature set for advanced users |
| **mapping** | 13 | Map enhancement and navigation |
| **analysis** | 10 | Data analysis and statistics |
| **highlighter** | 10 | Portal highlighting features |
| **machina** | 6 | Machina-specific functionality |

## Installation

1. **Install a userscript manager:**
   - Chrome: [Tampermonkey](https://chrome.google.com/webstore/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo)
   - Firefox: [Greasemonkey](https://addons.mozilla.org/firefox/addon/greasemonkey/)

2. **Create and install bundle:**
   - Run any of the creation tools above
   - Find the generated `.user.js` file in `build/bundles/`
   - Drag the file to your browser window
   - Click "Install" in the userscript manager

3. **Visit Intel Map:**
   - Go to https://intel.ingress.com
   - Plugins will load automatically

## Command Examples

```bash
# List all available plugins
python quick_bundle.py --list-plugins

# Search for specific plugins
python quick_bundle.py --search "portal"
python quick_bundle.py --search "highlight"

# Create custom bundle
python quick_bundle.py --plugins bookmarks draw-tools keys --name my-pack

# Create bundle by category
python quick_bundle.py --category "Map Tiles"
```

## Troubleshooting

### Bundle not loading plugins?
- Make sure you're using the latest generated bundle
- Check browser console for errors
- Try refreshing the Intel map page

### Encoding issues in batch files?
- Use `创建插件包.bat` instead of `create_bundle.bat`
- Or run Python scripts directly

### Need help?
- Run `python quick_bundle.py --help` for command options
- Use interactive mode: `python interactive_bundle_creator.py`
- Check `BUNDLE_CREATION_GUIDE.md` for detailed instructions

## Files Overview

- `创建插件包.bat` - Simple Windows batch file (Chinese-friendly)
- `create_bundle.bat` - Full Windows batch file (English)
- `interactive_bundle_creator.py` - Interactive Python script
- `quick_bundle.py` - Command-line Python tool
- `bundle_creator.py` - Core bundle creation library
- `BUNDLE_CREATION_GUIDE.md` - Detailed usage guide

---

**Enjoy your enhanced Ingress Intel experience!** 🎉