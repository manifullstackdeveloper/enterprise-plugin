#!/usr/bin/env python3
"""
Code Formatting Script
Automatically formats code according to project standards
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd, check=True):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            check=check,
            capture_output=True,
            text=True
        )
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        return False, e.stdout, e.stderr

def format_python_code(project_root):
    """Format Python code using black and isort"""
    print("🐍 Formatting Python code...")
    
    python_files = list(Path(project_root).rglob("*.py"))
    if not python_files:
        print("No Python files found")
        return True
    
    # Check if black is available
    success, _, _ = run_command("which black", check=False)
    if success:
        print("Running black formatter...")
        run_command(f"black {project_root}", check=False)
    
    # Check if isort is available
    success, _, _ = run_command("which isort", check=False)
    if success:
        print("Running isort...")
        run_command(f"isort {project_root}", check=False)
    
    return True

def format_javascript_code(project_root):
    """Format JavaScript/TypeScript code using prettier"""
    print("📜 Formatting JavaScript/TypeScript code...")
    
    js_files = list(Path(project_root).rglob("*.js")) + list(Path(project_root).rglob("*.ts"))
    if not js_files:
        print("No JavaScript/TypeScript files found")
        return True
    
    # Check if prettier is available
    success, _, _ = run_command("which prettier", check=False)
    if not success:
        success, _, _ = run_command("which npx", check=False)
        if success:
            print("Running prettier via npx...")
            run_command(f"npx prettier --write {project_root}", check=False)
    else:
        print("Running prettier...")
        run_command(f"prettier --write {project_root}", check=False)
    
    return True

def format_json_files(project_root):
    """Format JSON files"""
    print("📄 Formatting JSON files...")
    
    json_files = list(Path(project_root).rglob("*.json"))
    if not json_files:
        print("No JSON files found")
        return True
    
    # Use Python's json module to format
    import json
    for json_file in json_files:
        try:
            with open(json_file, 'r') as f:
                data = json.load(f)
            with open(json_file, 'w') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
                f.write('\n')
        except (json.JSONDecodeError, IOError) as e:
            print(f"Warning: Could not format {json_file}: {e}")
    
    return True

def main():
    """Main formatting function"""
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    
    print("🎨 Starting code formatting...")
    print(f"Project root: {project_root}")
    
    # Format different file types
    format_python_code(project_root)
    format_javascript_code(project_root)
    format_json_files(project_root)
    
    print("✅ Code formatting completed")
    return 0

if __name__ == "__main__":
    sys.exit(main())

