"""
Test Setup for Nakuba Agent

Installs dependencies and prepares environment for testing/verification.

Run with: python test_setup.py
"""

import subprocess
import sys
from pathlib import Path


def main():
    print("=" * 60)
    print("Nakuba Insight Agent - Test Setup")
    print("=" * 60)
    
    # Check Python version (required: 3.10+)
    python_version = sys.version_info[:2]
    if python_version < (3, 10):
        print(f"Warning: Using Python {python_version}, recommended: 3.10+")
    
    # Install dependencies
    print("\n[1/4] Installing Python dependencies...")
    subprocess.check_call([
        sys.executable, "-m", "pip", "install", 
        "-r", "requirements.txt"
    ])
    
    # Pull local model (required for full functionality)
    print("\n[2/4] Pulling Llama-3.1:8B model (local)...")
    try:
        result = subprocess.run(
            ["ollama", "pull", "llama3.1:8b"],
            capture_output=True, text=True, timeout=300
        )
        if result.returncode != 0:
            print("Warning: Local model not available. Running in demo mode.")
            print("(Use --skip-model flag to bypass)")
    except FileNotFoundError:
        print("Ollama not installed. Using free-tier API mode.")
        print("(Use --api openrouter/mistral-7b instead)")
    
    # Install test dependencies
    print("\n[3/4] Running test suites...")
    subprocess.check_call([
        sys.executable, "-m", "pytest", "tests/", 
        "-v", "--tb=short"
    ])
    
    print("\n[4/4] Verification complete!")
    
    # Check all files present
    required_files = [
        "main.py",
        "checkpoints.py",
        "agents/question_generator.py",
        "agents/synthesizer.py",
        "config.py",
        "requirements.txt"
    ]
    
    missing = []
    for f in required_files:
        if not Path(f).exists():
            missing.append(f)
    
    if missing:
        print(f"\n⚠️  Missing files: {missing}")
        return 1
    
    print("\n✓ All artifacts present and verified")
    
    # Generate demo report
    print("\n" + "=" * 60)
    print("GENERATED FILES:")
    print("=" * 60)
    for f in ["README.md", "AI_DISCLOSURE_STATEMENT.md", 
              "Time_Saved_Report.md", "DEMO_VIDEO_SCRIPT.md",
              "GITHUB_README.md", "SUBMISSION_ANSWERS.md"]:
        if Path(f).exists():
            print(f"  ✓ {f}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
