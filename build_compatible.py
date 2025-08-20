#!/usr/bin/env python3

"""Quick build script for IITC compatible version."""

import os
import sys
from pathlib import Path

def main():
    """Build IITC compatible version."""
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    print("Building IITC compatible version...")
    print("This version is designed to coexist with other userscript managers.")
    print()
    
    # Run the build with compatible settings
    exit_code = os.system("python build.py compatible")
    
    if exit_code == 0:
        print()
        print("✅ Build successful!")
        print()
        print("Generated files in build/compatible/:")
        build_dir = script_dir / "build" / "compatible"
        if build_dir.exists():
            print(f"  📄 {build_dir / 'total-conversion-build.user.js'}")
            plugins_dir = build_dir / "plugins"
            if plugins_dir.exists():
                plugin_count = len(list(plugins_dir.glob("*.user.js")))
                print(f"  📁 plugins/ ({plugin_count} plugin files)")
        print()
        print("Installation instructions:")
        print("1. Install the main script: total-conversion-build.user.js")
        print("2. Install desired plugins from the plugins/ directory")
        print("3. The scripts will automatically detect and work with other userscript managers")
        print()
        print("For more information, see COMPATIBILITY_GUIDE.md")
    else:
        print()
        print("❌ Build failed!")
        print("Please check the error messages above.")
        sys.exit(1)

if __name__ == "__main__":
    main()