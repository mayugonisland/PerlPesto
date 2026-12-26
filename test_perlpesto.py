# test_perlpesto.py
"""
Tests for PerlPesto module.
"""

import unittest
from perlpesto import PerlPesto

class TestPerlPesto(unittest.TestCase):
    """Test cases for PerlPesto class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = PerlPesto()
        self.assertIsInstance(instance, PerlPesto)
        
    def test_run_method(self):
        """Test the run method."""
        instance = PerlPesto()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
