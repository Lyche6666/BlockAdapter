# test_blockadapter.py
"""
Tests for BlockAdapter module.
"""

import unittest
from blockadapter import BlockAdapter

class TestBlockAdapter(unittest.TestCase):
    """Test cases for BlockAdapter class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockAdapter()
        self.assertIsInstance(instance, BlockAdapter)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockAdapter()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
