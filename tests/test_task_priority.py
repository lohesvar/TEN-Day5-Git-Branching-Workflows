import unittest
from src.task_priority import priority_score
class PriorityTests(unittest.TestCase):
    def test_score_multiplies_inputs(self): self.assertEqual(12,priority_score(4,3))
    def test_rejects_out_of_range_value(self):
        with self.assertRaises(ValueError): priority_score(0,3)
    def test_rejects_wrong_type(self):
        with self.assertRaises(TypeError): priority_score("4",3)
if __name__ == "__main__": unittest.main()
