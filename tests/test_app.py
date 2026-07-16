import unittest

from validation import validate_name

class TestValidation(unittest.TestCase):

    def test_name(self):

        self.assertEqual(
            validate_name("Ali"),
            "Ali"
        )

if __name__ == "__main__":

    unittest.main()