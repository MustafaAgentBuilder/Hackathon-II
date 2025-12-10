"""Setup tests for Phase 1 Console Todo Application - TDD Approach"""

import pytest
import sys
import subprocess
from pathlib import Path


def test_python_version():
    """Test that Python 3.13+ is available."""
    version = sys.version_info
    assert version.major >= 3, f"Python {version.major}.{version.minor} is not supported"
    assert version.minor >= 13, f"Python {version.major}.{version.minor} is not supported. Requires 3.13+"

def test_pyproject_toml_exists():
    """Test that pyproject.toml exists with correct configuration."""
    pyproject_path = Path("pyproject.toml")
    assert pyproject_path.exists(), "pyproject.toml must exist for UV package management"

    # Read and validate basic structure
    content = pyproject_path.read_text()
    assert "[project]" in content, "pyproject.toml must have [project] section"
    assert "name" in content, "pyproject.toml must specify project name"
    assert "version" in content, "pyproject.toml must specify version"

def test_uv_available():
    """Test that UV package manager is available."""
    try:
        result = subprocess.run(["uv", "--version"], capture_output=True, text=True, timeout=10)
        assert result.returncode == 0, "UV package manager must be available"
        assert "uv" in result.stdout.lower(), "UV must be in output"
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pytest.fail("UV package manager must be installed and available in PATH")

def test_project_structure():
    """Test that basic project structure exists."""
    # Check main directories
    assert Path("src").exists(), "src directory must exist"
    assert Path("src/models").exists(), "src/models directory must exist"
    assert Path("src/services").exists(), "src/services directory must exist"
    assert Path("src/cli").exists(), "src/cli directory must exist"
    assert Path("src/lib").exists(), "src/lib directory must exist"

    # Check test directories
    assert Path("tests").exists(), "tests directory must exist"
    assert Path("tests/unit").exists(), "tests/unit directory must exist"
    assert Path("tests/integration").exists(), "tests/integration directory must exist"

def test_python_packages():
    """Test that Python packages are properly initialized."""
    # Check __init__.py files exist
    init_files = [
        "src/__init__.py",
        "src/models/__init__.py",
        "src/services/__init__.py",
        "src/cli/__init__.py",
        "src/lib/__init__.py",
        "tests/__init__.py",
        "tests/unit/__init__.py",
        "tests/integration/__init__.py",
        "tests/fixtures/__init__.py"
    ]

    for init_file in init_files:
        assert Path(init_file).exists(), f"{init_file} must exist for Python package structure"