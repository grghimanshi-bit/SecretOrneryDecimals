#!/usr/bin/env python3
"""
Installation script for Hugging Face models and dependencies.
This script handles the manual installation of torch and transformers if needed.
"""

import subprocess
import sys

def install_package(package_name):
    """Install a package using pip."""
    print(f"Installing {package_name}...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", 
            package_name, "--quiet", "--no-warn-script-location"
        ])
        print(f"✓ {package_name} installed successfully")
        return True
    except Exception as e:
        print(f"✗ Failed to install {package_name}: {e}")
        return False

def main():
    print("=" * 60)
    print("Emotionally Adaptive Chatbot - Dependency Installer")
    print("=" * 60)
    print()
    
    packages = {
        "torch": "torch",
        "transformers": "transformers",
        "pandas": "pandas"
    }
    
    installed_count = 0
    failed_packages = []
    
    for name, package in packages.items():
        if install_package(package):
            installed_count += 1
        else:
            failed_packages.append(name)
    
    print()
    print("=" * 60)
    print(f"Installation complete: {installed_count}/{len(packages)} packages installed")
    
    if failed_packages:
        print(f"\nFailed packages: {', '.join(failed_packages)}")
        print("\nNote: You may need to manually install these packages:")
        print("  python -m pip install torch transformers pandas")
    else:
        print("\n✓ All dependencies installed successfully!")
        print("\nYou can now run:")
        print("  - Streamlit app: streamlit run app.py --server.port 5000")
        print("  - CLI version: python cli_chatbot.py")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
