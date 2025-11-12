#!/usr/bin/env python3
"""
Test runner for emotion detection functionality.

This script runs all tests related to emotion detection, including:
- Unit tests for individual components
- Integration tests for API endpoints
- Performance tests for the service

Usage:
    python run_emotion_detection_tests.py
    python run_emotion_detection_tests.py --unit-only
    python run_emotion_detection_tests.py --integration-only
    python run_emotion_detection_tests.py --performance-only
    python run_emotion_detection_tests.py --verbose
"""

import argparse
import os
import sys
import subprocess
from pathlib import Path

# Add the backend directory to the Python path
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))


def run_command(cmd, cwd=None):
    """Run a command and return the result"""
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(
        cmd, 
        cwd=cwd or backend_dir,
        capture_output=True,
        text=True
    )
    
    if result.stdout:
        print(result.stdout)
    
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    
    return result.returncode == 0


def run_unit_tests(verbose=False):
    """Run unit tests for emotion detection components"""
    print("\n=== Running Unit Tests ===")
    
    test_files = [
        "tests/unit/test_emotion_detection_service.py",
        "tests/unit/test_emotion_analyzers.py"
    ]
    
    cmd = ["python", "-m", "pytest"]
    
    if verbose:
        cmd.append("-v")
    
    cmd.extend(test_files)
    
    return run_command(cmd)


def run_integration_tests(verbose=False):
    """Run integration tests for emotion detection API"""
    print("\n=== Running Integration Tests ===")
    
    test_files = [
        "tests/integration/test_emotion_detection_api.py"
    ]
    
    cmd = ["python", "-m", "pytest"]
    
    if verbose:
        cmd.append("-v")
    
    cmd.extend(test_files)
    
    return run_command(cmd)


def run_performance_tests(verbose=False):
    """Run performance tests for emotion detection service"""
    print("\n=== Running Performance Tests ===")
    
    test_files = [
        "tests/performance/test_emotion_detection_performance.py"
    ]
    
    cmd = ["python", "-m", "pytest"]
    
    if verbose:
        cmd.append("-v")
    
    cmd.extend(test_files)
    
    return run_command(cmd)


def run_all_tests(verbose=False):
    """Run all emotion detection tests"""
    print("\n=== Running All Emotion Detection Tests ===")
    
    test_files = [
        "tests/unit/test_emotion_detection_service.py",
        "tests/unit/test_emotion_analyzers.py",
        "tests/integration/test_emotion_detection_api.py",
        "tests/performance/test_emotion_detection_performance.py"
    ]
    
    cmd = ["python", "-m", "pytest"]
    
    if verbose:
        cmd.append("-v")
    
    cmd.extend(test_files)
    
    return run_command(cmd)


def check_dependencies():
    """Check if required dependencies are installed"""
    print("\n=== Checking Dependencies ===")
    
    required_packages = [
        "pytest",
        "pytest-asyncio",
        "Pillow",
        "numpy",
        "opencv-python",
        "tensorflow",
        "deepface"
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} (missing)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\nMissing packages: {', '.join(missing_packages)}")
        print("Install with: pip install " + " ".join(missing_packages))
        return False
    
    return True


def main():
    """Main function to run the test suite"""
    parser = argparse.ArgumentParser(description="Run emotion detection tests")
    
    parser.add_argument(
        "--unit-only", 
        action="store_true", 
        help="Run only unit tests"
    )
    
    parser.add_argument(
        "--integration-only", 
        action="store_true", 
        help="Run only integration tests"
    )
    
    parser.add_argument(
        "--performance-only", 
        action="store_true", 
        help="Run only performance tests"
    )
    
    parser.add_argument(
        "--verbose", 
        action="store_true", 
        help="Run tests in verbose mode"
    )
    
    parser.add_argument(
        "--skip-deps", 
        action="store_true", 
        help="Skip dependency check"
    )
    
    args = parser.parse_args()
    
    # Check dependencies
    if not args.skip_deps:
        if not check_dependencies():
            print("\nDependency check failed. Install missing packages or use --skip-deps to continue.")
            return 1
    
    # Run tests based on arguments
    success = True
    
    if args.unit_only:
        success = run_unit_tests(args.verbose)
    elif args.integration_only:
        success = run_integration_tests(args.verbose)
    elif args.performance_only:
        success = run_performance_tests(args.verbose)
    else:
        success = run_all_tests(args.verbose)
    
    # Print summary
    if success:
        print("\n✓ All tests passed!")
        return 0
    else:
        print("\n✗ Some tests failed.")
        return 1


if __name__ == "__main__":
    sys.exit(main())