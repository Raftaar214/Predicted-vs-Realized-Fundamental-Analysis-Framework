#!/usr/bin/env/python3
"""
Development workflow commands for the Predicted vs Realized Framework

Usage:
    python dev.py [command]

Commands:
    install-dev     Install development dependencies
    test            Run tests
    clean           Remove build artifacts
    docs            Generate documentation
"""

import subprocess
import sys
import shutil
from pathlib import Path


def run_command(cmd, description):
    """Run a shell command"""
    print(f"\n{'='*60}")
    print(f"  {description}")
    print(f"{'='*60}")
    result = subprocess.run(cmd, shell=True)
    return result.returncode == 0


def install_dev():
    """Install development dependencies"""
    return run_command(
        "pip install -r requirements.txt && pip install jupyter pytest pytest-cov nbconvert",
        "Installing Development Dependencies"
    )


def test():
    """Run tests"""
    return run_command(
        "python -m pytest test_framework.py -v",
        "Running Tests"
    )


def clean():
    """Clean build artifacts"""
    dirs_to_clean = ['__pycache__', '.pytest_cache', '.coverage', 'build', 'dist', '*.egg-info']
    
    print(f"\n{'='*60}")
    print(f"  Cleaning Build Artifacts")
    print(f"{'='*60}")
    
    for pattern in dirs_to_clean:
        for dir_path in Path('.').rglob(pattern):
            if dir_path.is_dir():
                print(f"  Removing {dir_path}")
                shutil.rmtree(dir_path)
    
    return True


def docs():
    """Generate documentation"""
    return run_command(
        "jupyter nbconvert --to html Predicted_vs_Realized_Fundamental_Analysis_Framework.ipynb",
        "Generating HTML Documentation"
    )


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    command = sys.argv[1]
    
    commands = {
        'install-dev': install_dev,
        'test': test,
        'clean': clean,
        'docs': docs,
    }
    
    if command in commands:
        success = commands[command]()
        sys.exit(0 if success else 1)
    else:
        print(f"Unknown command: {command}")
        print(__doc__)
        sys.exit(1)
