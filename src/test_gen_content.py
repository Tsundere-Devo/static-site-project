import unittest
from gencontent import extract_title

class Test_Gencontent(unittest.TestCase):
    def test_extract_title_plain(self):
        line = "Some intro text\n# Trail Guide"
        self.assertEqual(extract_title(line), "Trail Guide")