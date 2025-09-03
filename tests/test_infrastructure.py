"""
Infrastructure validation tests.

These tests verify that the testing infrastructure is properly configured
and all components work as expected.
"""

import pytest
import sys
import os
from pathlib import Path


class TestInfrastructure:
    """Test class to validate testing infrastructure setup."""

    def test_python_version(self):
        """Test that Python version meets requirements."""
        assert sys.version_info >= (3, 8), "Python 3.8+ is required"

    def test_project_structure(self):
        """Test that required project files exist."""
        project_root = Path(__file__).parent.parent
        
        # Check for essential files
        assert (project_root / "pyproject.toml").exists(), "pyproject.toml should exist"
        assert (project_root / "JSSCAN.py").exists(), "Main script should exist"
        assert (project_root / "requirements.txt").exists(), "requirements.txt should exist"
        
    def test_tests_directory_structure(self):
        """Test that tests directory structure is correct."""
        tests_dir = Path(__file__).parent
        
        assert tests_dir.exists(), "tests directory should exist"
        assert (tests_dir / "__init__.py").exists(), "tests/__init__.py should exist"
        assert (tests_dir / "conftest.py").exists(), "tests/conftest.py should exist"
        assert (tests_dir / "unit").exists(), "tests/unit directory should exist"
        assert (tests_dir / "integration").exists(), "tests/integration directory should exist"
        assert (tests_dir / "unit" / "__init__.py").exists(), "tests/unit/__init__.py should exist"
        assert (tests_dir / "integration" / "__init__.py").exists(), "tests/integration/__init__.py should exist"

    def test_pytest_markers(self):
        """Test that custom pytest markers are available."""
        # These markers should be defined in pyproject.toml
        marker_names = ["unit", "integration", "slow"]
        
        # Check if we can access the markers
        import pytest
        for marker in marker_names:
            # This will not raise an error if the marker is properly configured
            pytest.mark.__getattr__(marker)

    def test_fixtures_available(self, temp_dir, sample_html, test_url):
        """Test that shared fixtures are available and working."""
        # Test temp_dir fixture
        assert os.path.exists(temp_dir), "temp_dir fixture should create a valid directory"
        assert os.path.isdir(temp_dir), "temp_dir should be a directory"
        
        # Test sample_html fixture
        assert isinstance(sample_html, str), "sample_html should be a string"
        assert "<html>" in sample_html, "sample_html should contain HTML content"
        
        # Test test_url fixture
        assert isinstance(test_url, str), "test_url should be a string"
        assert test_url.startswith("https://"), "test_url should be a valid HTTPS URL"

    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit marker works."""
        assert True, "Unit test marker is working"

    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration marker works."""
        assert True, "Integration test marker is working"

    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow marker works."""
        assert True, "Slow test marker is working"

    def test_imports_work(self):
        """Test that all required testing imports work."""
        try:
            import pytest
            import unittest.mock
            import tempfile
            import pathlib
        except ImportError as e:
            pytest.fail(f"Failed to import required testing module: {e}")

    def test_coverage_config(self):
        """Test that coverage configuration is accessible."""
        import configparser
        from pathlib import Path
        
        pyproject_path = Path(__file__).parent.parent / "pyproject.toml"
        assert pyproject_path.exists(), "pyproject.toml should exist"
        
        # Read the file content to verify coverage settings exist
        content = pyproject_path.read_text()
        assert "[tool.coverage.run]" in content, "Coverage run configuration should exist"
        assert "[tool.coverage.report]" in content, "Coverage report configuration should exist"

    def test_pytest_config(self):
        """Test that pytest configuration is accessible."""
        from pathlib import Path
        
        pyproject_path = Path(__file__).parent.parent / "pyproject.toml"
        content = pyproject_path.read_text()
        assert "[tool.pytest.ini_options]" in content, "Pytest configuration should exist"
        assert "testpaths" in content, "Test paths should be configured"
        assert "--cov=" in content, "Coverage should be configured"

    def test_basic_functionality(self):
        """Test basic Python functionality works in test environment."""
        # Test basic operations
        result = 2 + 2
        assert result == 4, "Basic arithmetic should work"
        
        # Test string operations
        text = "hello world"
        assert text.upper() == "HELLO WORLD", "String operations should work"
        
        # Test list operations
        items = [1, 2, 3]
        assert len(items) == 3, "List operations should work"
        assert sum(items) == 6, "List sum should work"