import unittest

from .queue_solution_entrypoint import QueueSolution
from .queue_solution_legacy import Queue
from lib.solutions.IWC.task_types import TaskSubmission, TaskDispatch


class QueueSolutionLegacyTests(unittest.TestCase):
    def test__rule_of_3(self):
        queue = Queue()

        queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp="2024-01-01T00:00:00Z"))
        queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp="2024-01-01T00:00:00Z"))
        queue.enqueue(TaskSubmission(user_id=1, provider="3", timestamp="2024-01-01T00:00:00Z"))
        queue.enqueue(TaskSubmission(user_id=1, provider="4", timestamp="2024-01-01T00:00:00Z"))

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="1"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="3"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="4"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="2"))

        self.assertIsNone(queue.dequeue())
    
    def test__timestamp_ordering(self):
        queue = Queue()

        queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp='2025-10-20 12:05:00'))
        queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:00:00'))

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="2"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="1"))
        self.assertIsNone(queue.dequeue())

    def test__dependency_ordering(self):
        queue = Queue()

        queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp='2025-10-20 12:00:00'))
        queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:05:00'))

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="2"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="1"))
        self.assertIsNone(queue.dequeue())
    
    def test__size(self):
        queue = Queue()

        self.assertEqual(queue.size, 0)

        queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp='2025-10-20 12:00:00'))
        self.assertEqual(queue.size, 1)

        queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:05:00'))
        self.assertEqual(queue.size, 2)

        queue.dequeue()
        self.assertEqual(queue.size, 1)

        # ensure we can go back up after having started going down
        queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:05:00'))
        self.assertEqual(queue.size, 2)

        queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:05:00'))
        self.assertEqual(queue.size, 3)

        queue.dequeue()
        self.assertEqual(queue.size, 2)

        queue.dequeue()
        self.assertEqual(queue.size, 1)

        queue.dequeue()
        self.assertEqual(queue.size, 0)


class QueueSolutionTests(unittest.TestCase):
    def test__rule_of_3(self):
        queue = QueueSolution()

        size = queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp="2024-01-01T00:00:00Z"))
        self.assertEqual(size, 1)

        size = queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp="2024-01-01T00:00:00Z"))
        self.assertEqual(size, 2)

        size = queue.enqueue(TaskSubmission(user_id=1, provider="3", timestamp="2024-01-01T00:00:00Z"))
        self.assertEqual(size, 3)

        size = queue.enqueue(TaskSubmission(user_id=1, provider="4", timestamp="2024-01-01T00:00:00Z"))
        self.assertEqual(size, 4)

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="1"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="3"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="4"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="2"))
        self.assertIsNone(queue.dequeue())
    
    def test__timestamp_ordering(self):
        queue = QueueSolution()

        queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp='2025-10-20 12:05:00'))
        queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:00:00'))

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="2"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="1"))
        self.assertIsNone(queue.dequeue())

    def test__dependency_ordering(self):
        queue = QueueSolution()

        queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp='2025-10-20 12:00:00'))
        queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:05:00'))

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="2"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="1"))
        self.assertIsNone(queue.dequeue())


