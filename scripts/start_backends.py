#!/usr/bin/env python3
"""
Quick Start Script for LCA Backend Services
==========================================

This script launches the central backend manager which runs both services.
"""

import subprocess
import sys
from pathlib import Path

def main():
    print("🚀 EcoLCA Pro - Backend Launcher")
    print("=" * 50)
    
    # Get project root
    project_root = Path(__file__).parent.parent
    
    # Python executable
    python_exe = project_root / ".venv" / "Scripts" / "python.exe"
    if not python_exe.exists():
        python_exe = sys.executable
    
    # Central backend path
    central_backend = project_root / "backend" / "main.py"
    
    if not central_backend.exists():
        print(f"❌ Central backend not found at {central_backend}")
        sys.exit(1)
    
    print(f"\n📍 Central Backend: {central_backend}")
    print(f"🐍 Python: {python_exe}")
    
    print("\n" + "=" * 50)
    print("Choose an option:")
    print("  1. Start Central Backend (Both Services)")
    print("  2. Start Aluminum Only (Port 5000)")
    print("  3. Start Copper Only (Port 5001)")
    print("  4. Exit")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    if choice == "1":
        print("\n🚀 Starting Central Backend Manager...\n")
        try:
            subprocess.run([str(python_exe), str(central_backend)])
        except KeyboardInterrupt:
            print("\n\n✅ Shutdown complete")
    
    elif choice == "2":
        aluminum_app = project_root / "backend" / "aluminum" / "app.py"
        print("\n🔬 Starting Aluminum Backend...")
        subprocess.run([str(python_exe), str(aluminum_app)])
    
    elif choice == "3":
        copper_app = project_root / "backend" / "copper" / "app.py"
        print("\n🔶 Starting Copper Backend...")
        subprocess.run([str(python_exe), str(copper_app)])
    
    elif choice == "4":
        print("\n👋 Goodbye!")
        return
    
    else:
        print("\n❌ Invalid choice!")
        return

if __name__ == "__main__":
    main()
