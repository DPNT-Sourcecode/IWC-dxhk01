import unittest

from .queue_solution_entrypoint import QueueSolution


class QueueSolutionTests(unittest.TestCase):
    def test_queue_solution(self):
        from solutions.IWC.queue_solution_entrypoint import QueueSolution
        queue_solution = QueueSolution()
        self.assertEqual(queue_solution.solve(), "Expected Result")
