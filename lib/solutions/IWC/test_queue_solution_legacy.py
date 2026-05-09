import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
# AI-generated, but tests are running now...

import unittest
from time import sleep

from lib.solutions.IWC.queue_solution_legacy import Queue
from solutions.IWC.task_types import TaskSubmission, TaskDispatch


class QueueSolutionNewTests(unittest.TestCase):
    def test__rule_of_3(self):
        queue = Queue()

        self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp="2024-01-01T00:00:00Z")), 1)
        self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp="2024-01-01T00:00:00Z")), 2)
        self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="3", timestamp="2024-01-01T00:00:00Z")), 3)
        self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="4", timestamp="2024-01-01T00:00:00Z")), 4)

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="1"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="3"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="4"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="2"))

        self.assertIsNone(queue.dequeue())
    
    def test__timestamp_ordering(self):
        queue = Queue()

        self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp='2025-10-20 12:05:00')), 1)
        self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:00:00')), 2)

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="2"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="1"))
        self.assertIsNone(queue.dequeue())

    def test__dependency_ordering(self):
        queue = Queue()

        # constsnts defined inside QueueLegacy show that credit check is dependent on companies_house
        self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="credit_check", timestamp='2025-10-20 12:00:00')), 2)

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="credit_check"))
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
        queue.enqueue(TaskSubmission(user_id=3, provider="2", timestamp='2025-10-20 12:05:00'))
        self.assertEqual(queue.size, 2)

        queue.enqueue(TaskSubmission(user_id=4, provider="2", timestamp='2025-10-20 12:05:00'))
        self.assertEqual(queue.size, 3)

        queue.dequeue()
        self.assertEqual(queue.size, 2)

        queue.dequeue()
        self.assertEqual(queue.size, 1)

        queue.dequeue()
        self.assertEqual(queue.size, 0)

    # use freeze_time ? or use a custom method for timestamps?
    # use custom method to avoid introducing dependencies for a single test/small feature    
    # @mock.patch()
    def test__age(self):
        queue = Queue()
        self.assertEqual(queue.age, 0)

        sleep(0.01)  # small sleep, don't want to make test-suite slow, but want to show that current implementation always returns 0
        self.assertEqual(queue.age, 0)

    def test__purge(self):
        queue = Queue()

        queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp='2025-10-20 12:00:00'))
        queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:05:00'))

        self.assertEqual(queue.size, 2)

        queue.purge()

        self.assertEqual(queue.size, 0)
        self.assertIsNone(queue.dequeue())
    
    def test__deduplication(self):
        # new test is failing - good news! Now let's implement de-duplication
        queue = Queue()

        queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp='2025-10-20 12:00:00'))
        queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp='2025-10-20 12:05:00'))
        queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp='2025-10-20 12:05:00'))

        self.assertEqual(queue.size, 2)

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
        self.assertIsNone(queue.dequeue())

    def test__bug(self):
        queue = Queue()

        self.assertEqual(1, queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp='2025-10-20 12:00:00')))
        self.assertEqual(1, queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp='2025-10-20 12:00:00')))
        self.assertEqual(2, queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp='2025-10-20 12:00:00')))

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
        self.assertIsNone(queue.dequeue())

# unexpected error: Internal notification: Task hash (1, 'companies_house') not found in de-duplication set
# maybe this bugfix will fix that failing test on remote?

# id = IWC_R2_S2_001, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
# id = IWC_R2_S2_002, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 2  # OK, so enqueue should still return n+1, even though this is a dupe. If we submit this dupe again, should it return n+2?
# id = IWC_R2_S2_003, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 3
# id = IWC_R2_S2_004, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
# id = IWC_R2_S2_005, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}  # this isn't right... this wants me to return the duplciated task?
# This returning of the duplicated task seems at odds with the spec given: ... so the queue size does not change. ...

# Result is: FAILED
# Some requests have failed (5/49). Here are some of them:

# Test: IWC_R2_S2_002 | Method: enqueue | Params: [{"provider":"bank_statements","user_id":1,"timestamp":"2025-10-20 12:00:00"}]
# Assertion: equals
# Expected: 1
# Actual:   2

# ----------------------------------------

# Test: IWC_R2_S2_003 | Method: enqueue | Params: [{"provider":"id_verification","user_id":1,"timestamp":"2025-10-20 12:00:00"}]
# Assertion: equals
# Expected: 2
# Actual:   3

# ----------------------------------------
# Test: IWC_R2_S2_005 | Method: dequeue | Params: []
# Assertion: equals
# Expected: {"provider":"id_verification","user_id":1}
# Actual:   {"provider":"bank_statements","user_id":1}

# ----------------------------------------






# absolute moron, the test runner probably isn't looking at my new code, I probably need to update the legacy file.





# R2_S008 also failing...
# id = IWC_R2_S8_000, req = purge(), resp = true
# id = IWC_R2_S8_001, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:02:00","user_id":1}), resp = 1
# id = IWC_R2_S8_002, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:04:00","user_id":1}), resp = 2
# id = IWC_R2_S8_003, req = enqueue({"provider":"credit_check","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 3
# id = IWC_R2_S8_004, req = dequeue(), resp = {"provider":"credit_check","user_id":1}
# id = IWC_R2_S8_005, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
# id = IWC_R2_S8_006, req = dequeue(), resp = {"provider":"id_verification","user_id":1}


# Test: IWC_R2_S8_004 | Method: dequeue | Params: []
# Assertion: equals
# Expected: {"provider":"companies_house","user_id":1}
# Actual:   {"provider":"credit_check","user_id":1}

# ----------------------------------------

# Test: IWC_R2_S8_005 | Method: dequeue | Params: []
# Assertion: equals
# Expected: {"provider":"credit_check","user_id":1}
# Actual:   {"provider":"companies_house","user_id":1}

# credit check is dependent on companies_house. 


if __name__ == "__main__":
    unittest.main()



