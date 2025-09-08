"""
Tests for the main module.
"""

import pytest
from unittest.mock import patch

from src.main import main


class TestMain:
    """Test cases for the main function."""
    
    def test_main_returns_zero_on_success(self):
        """Test that main returns 0 on successful execution."""
        result = main([])
        assert result == 0
    
    def test_main_with_args(self):
        """Test main function with command line arguments."""
        result = main(["--test", "arg"])
        assert result == 0
    
    @patch('sys.argv', ['main.py', '--help'])
    def test_main_without_args(self):
        """Test main function without explicit arguments."""
        result = main()
        assert result == 0
