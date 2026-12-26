# test_lualadoo.py
"""
Tests for LuaLadoo module.
"""

import unittest
from lualadoo import LuaLadoo

class TestLuaLadoo(unittest.TestCase):
    """Test cases for LuaLadoo class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = LuaLadoo()
        self.assertIsInstance(instance, LuaLadoo)
        
    def test_run_method(self):
        """Test the run method."""
        instance = LuaLadoo()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
