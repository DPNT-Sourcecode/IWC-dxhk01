import unittest


class SumSolution:
    
    def compute(self, x, y):
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            return x + y
        else:
            raise ValueError("Both arguments must be numbers")


class SumSolutionTests(unittest.TestCase):

    def test_sum(self):
        solution = SumSolution()
        self.assertEqual(solution.compute(1, 2), 3)
        self.assertEqual(solution.compute(-1, 1), 0)
        self.assertEqual(solution.compute(2.5, 3.5), 6.0)

    def test_sum_with_non_numbers(self):
        solution = SumSolution()
        with self.assertRaises(ValueError):
            solution.compute("1", 2)
        with self.assertRaises(ValueError):
            solution.compute(1, "2")
        with self.assertRaises(ValueError):
            solution.compute("1", "2")


if __name__ == "__main__":
    unittest.main()

