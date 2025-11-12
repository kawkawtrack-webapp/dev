"""
Test Runner Script for Meal Scanner Tests
Provides a convenient way to run different test suites
"""

import sys
import os
import subprocess
import argparse
from pathlib import Path


def run_command(command, description):
    """Run a command and handle the result"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"{'='*60}")
    print(f"Command: {command}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            text=True,
            capture_output=True
        )
        
        print(f"✅ {description} completed successfully")
        if result.stdout:
            print(f"Output:\n{result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed with exit code {e.returncode}")
        if e.stdout:
            print(f"Output:\n{e.stdout}")
        if e.stderr:
            print(f"Error:\n{e.stderr}")
        return False


def main():
    """Main function to run tests"""
    parser = argparse.ArgumentParser(description="Run meal scanner tests")
    parser.add_argument(
        "--type",
        choices=["unit", "integration", "api", "performance", "all"],
        default="all",
        help="Type of tests to run"
    )
    parser.add_argument(
        "--coverage",
        action="store_true",
        help="Generate coverage report"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Verbose output"
    )
    
    args = parser.parse_args()
    
    # Change to backend directory
    backend_dir = Path(__file__).parent.parent
    os.chdir(backend_dir)
    
    # Set environment variables for testing
    os.environ["PYTHONPATH"] = str(backend_dir)
    os.environ["TESTING"] = "true"
    
    # Build test commands
    commands = []
    
    if args.type in ["unit", "all"]:
        commands.append((
            "pytest -m unit tests/test_meal_scanner_unit.py -v",
            "Unit Tests"
        ))
    
    if args.type in ["integration", "all"]:
        commands.append((
            "pytest -m integration tests/test_meal_scanner_integration.py -v",
            "Integration Tests"
        ))
    
    if args.type in ["api", "all"]:
        commands.append((
            "pytest -m api tests/test_meal_scanner_api.py -v",
            "API Contract Tests"
        ))
    
    if args.type in ["performance", "all"]:
        commands.append((
            "pytest -m performance tests/test_meal_scanner_performance.py -v",
            "Performance and Load Tests"
        ))
    
    if args.type in ["all"]:
        commands.append((
            "pytest -m malaysian tests/test_malaysian_nutrition.py -v",
            "Malaysian Nutrition Tests"
        ))
    
    # Add coverage options if requested
    if args.coverage:
        commands = [
            (
                f"{cmd} --cov=services --cov-report=html --cov-report=term-missing",
                f"{desc} with Coverage"
            )
            for cmd, desc in commands
        ]
    
    # Add verbose option if requested
    if args.verbose:
        commands = [
            (
                f"{cmd} -v -s",
                f"{desc} (Verbose)"
            )
            for cmd, desc in commands
        ]
    
    # Run commands
    success_count = 0
    total_count = len(commands)
    
    for command, description in commands:
        if run_command(command, description):
            success_count += 1
    
    # Print summary
    print(f"\n{'='*60}")
    print(f"Test Summary")
    print(f"{'='*60}")
    print(f"Total test suites: {total_count}")
    print(f"Successful: {success_count}")
    print(f"Failed: {total_count - success_count}")
    
    if success_count == total_count:
        print("✅ All test suites completed successfully!")
        return 0
    else:
        print("❌ Some test suites failed!")
        return 1


if __name__ == "__main__":
    sys.exit(main())