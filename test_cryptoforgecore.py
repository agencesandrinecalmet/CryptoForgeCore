# test_cryptoforgecore.py
"""
Tests for CryptoForgeCore module.
"""

import unittest
from cryptoforgecore import CryptoForgeCore

class TestCryptoForgeCore(unittest.TestCase):
    """Test cases for CryptoForgeCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoForgeCore()
        self.assertIsInstance(instance, CryptoForgeCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoForgeCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
