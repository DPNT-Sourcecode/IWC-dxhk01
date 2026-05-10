import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
# AI-generated, but tests are running now...

import unittest
from time import sleep

from lib.solutions.IWC.queue_solution_legacy import Queue
from solutions.IWC.task_types import TaskSubmission, TaskDispatch


class QueueSolutionNewTests(unittest.TestCase):
    # def test__rule_of_3(self):
    #     queue = Queue()

    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp="2024-01-01T00:00:00Z")), 1)
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp="2024-01-01T00:00:00Z")), 2)
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="3", timestamp="2024-01-01T00:00:00Z")), 3)
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="4", timestamp="2024-01-01T00:00:00Z")), 4)

    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="1"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="3"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="4"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="2"))

    #     self.assertIsNone(queue.dequeue())
    
    # def test__timestamp_ordering(self):
    #     queue = Queue()

    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp='2025-10-20 12:05:00')), 1)
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:00:00')), 2)

    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="2"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="1"))
    #     self.assertIsNone(queue.dequeue())

    # def test__dependency_ordering(self):
    #     queue = Queue()

    #     # constsnts defined inside QueueLegacy show that credit check is dependent on companies_house
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="credit_check", timestamp='2025-10-20 12:00:00')), 2)

    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="credit_check"))
    #     self.assertIsNone(queue.dequeue())
    
    # def test__size(self):
    #     queue = Queue()

    #     self.assertEqual(queue.size, 0)

    #     queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp='2025-10-20 12:00:00'))
    #     self.assertEqual(queue.size, 1)

    #     queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:05:00'))
    #     self.assertEqual(queue.size, 2)

    #     queue.dequeue()
    #     self.assertEqual(queue.size, 1)

    #     # ensure we can go back up after having started going down
    #     queue.enqueue(TaskSubmission(user_id=3, provider="2", timestamp='2025-10-20 12:05:00'))
    #     self.assertEqual(queue.size, 2)

    #     queue.enqueue(TaskSubmission(user_id=4, provider="2", timestamp='2025-10-20 12:05:00'))
    #     self.assertEqual(queue.size, 3)

    #     queue.dequeue()
    #     self.assertEqual(queue.size, 2)

    #     queue.dequeue()
    #     self.assertEqual(queue.size, 1)

    #     queue.dequeue()
    #     self.assertEqual(queue.size, 0)

    # def test__purge(self):
    #     queue = Queue()

    #     queue.enqueue(TaskSubmission(user_id=1, provider="1", timestamp='2025-10-20 12:00:00'))
    #     queue.enqueue(TaskSubmission(user_id=2, provider="2", timestamp='2025-10-20 12:05:00'))

    #     self.assertEqual(queue.size, 2)

    #     queue.purge()

    #     self.assertEqual(queue.size, 0)
    #     self.assertIsNone(queue.dequeue())
    
    # def test__deduplication(self):
    #     # new test is failing - good news! Now let's implement de-duplication
    #     queue = Queue()

    #     queue.enqueue(TaskSubmission(user_id=1, provider="bank_statementsX", timestamp='2025-10-20 12:00:00'))
    #     queue.enqueue(TaskSubmission(user_id=1, provider="bank_statementsX", timestamp='2025-10-20 12:05:00'))
    #     queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp='2025-10-20 12:05:00'))

    #     self.assertEqual(queue.size, 2)

    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statementsX"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     self.assertIsNone(queue.dequeue())

    # def test__bug(self):
    #     queue = Queue()

    #     self.assertEqual(1, queue.enqueue(TaskSubmission(user_id=1, provider="bank_statementsX", timestamp='2025-10-20 12:00:00')))
    #     self.assertEqual(1, queue.enqueue(TaskSubmission(user_id=1, provider="bank_statementsX", timestamp='2025-10-20 12:00:00')))
    #     self.assertEqual(2, queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp='2025-10-20 12:00:00')))

    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statementsX"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     self.assertIsNone(queue.dequeue())

    # def test__bug2(self):
    #     queue = Queue()

    #     self.assertEqual(1, queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp='2025-10-20 12:02:00')))
    #     self.assertEqual(2, queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp='2025-10-20 12:04:00')))
    #     self.assertEqual(3, queue.enqueue(TaskSubmission(user_id=1, provider="credit_check", timestamp='2025-10-20 12:00:00')))

    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="credit_check"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     self.assertIsNone(queue.dequeue())

    #     # The problem is: The credit_check has a timestamp of 12:00 but the exisitng cmpanies_ouse is 12:02
    #     # but because companies_house already exists, the 12:00 timestamp for credit_check is not being added
    #     # so when we get a duplciate task, we need to check the timestamp of the existing one and ensure that the earliest tiemstamp is used
    #     # This is linear search along a queue - it will be slow...

    # def test__R2__all(self):
    #     queue = Queue()

    #     # id = IWC_R2_S1_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R2_S1_001, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R2_S1_002, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R2_S1_003, req = size(), resp = 1
    #     self.assertEqual(queue.size, 1)
    #     # id = IWC_R2_S1_004, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))

    #     # id = IWC_R2_S2_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R2_S2_001, req = enqueue({"provider":"bank_statementsX","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statementsX", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R2_S2_002, req = enqueue({"provider":"bank_statementsX","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statementsX", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R2_S2_003, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:00:00")), 2)
    #     # id = IWC_R2_S2_004, req = dequeue(), resp = {"provider":"bank_statementsX","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statementsX"))
    #     # id = IWC_R2_S2_005, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))

    #     # id = IWC_R2_S3_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R2_S3_001, req = enqueue({"provider":"bank_statementsX","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statementsX", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R2_S3_002, req = enqueue({"provider":"bank_statementsX","timestamp":"2025-10-20 12:00:00","user_id":2}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="bank_statementsX", timestamp="2025-10-20 12:00:00")), 2)
    #     # id = IWC_R2_S3_003, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:00:00")), 3)
    #     # id = IWC_R2_S3_004, req = dequeue(), resp = {"provider":"bank_statementsX","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statementsX"))
    #     # id = IWC_R2_S3_005, req = dequeue(), resp = {"provider":"bank_statementsX","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="bank_statementsX"))
    #     # id = IWC_R2_S3_006, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))

    #     # id = IWC_R2_S4_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R2_S4_001, req = enqueue({"provider":"bank_statementsX","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statementsX", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R2_S4_002, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:01:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:01:00")), 2)
    #     # id = IWC_R2_S4_003, req = dequeue(), resp = {"provider":"bank_statementsX","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statementsX"))
    #     # id = IWC_R2_S4_004, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))

    #     # id = IWC_R2_S5_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R2_S5_001, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:01:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:01:00")), 1)
    #     # id = IWC_R2_S5_002, req = enqueue({"provider":"bank_statementsX","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statementsX", timestamp="2025-10-20 12:00:00")), 2)
    #     # id = IWC_R2_S5_003, req = dequeue(), resp = {"provider":"bank_statementsX","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statementsX"))
    #     # id = IWC_R2_S5_004, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))

    #     # id = IWC_R2_S6_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R2_S6_001, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:02:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:02:00")), 1)
    #     # id = IWC_R2_S6_002, req = enqueue({"provider":"bank_statementsX","timestamp":"2025-10-20 12:01:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statementsX", timestamp="2025-10-20 12:01:00")), 2)
    #     # id = IWC_R2_S6_003, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:00:00")), 3)
    #     # id = IWC_R2_S6_004, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     # id = IWC_R2_S6_005, req = dequeue(), resp = {"provider":"bank_statementsX","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statementsX"))
    #     # id = IWC_R2_S6_006, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))

    #     # id = IWC_R2_S7_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R2_S7_001, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:04:00","user_id":3}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=3, provider="companies_house", timestamp="2025-10-20 12:04:00")), 1)
    #     # id = IWC_R2_S7_002, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:00:00")), 2)
    #     # id = IWC_R2_S7_003, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:01:00","user_id":2}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="companies_house", timestamp="2025-10-20 12:01:00")), 3)
    #     # id = IWC_R2_S7_004, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     # id = IWC_R2_S7_005, req = dequeue(), resp = {"provider":"companies_house","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="companies_house"))
    #     # id = IWC_R2_S7_006, req = dequeue(), resp = {"provider":"companies_house","user_id":3}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=3, provider="companies_house"))

    #     # id = IWC_R2_S8_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R2_S8_001, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:02:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:02:00")), 1)
    #     # id = IWC_R2_S8_002, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:04:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:04:00")), 2)
    #     # id = IWC_R2_S8_003, req = enqueue({"provider":"credit_check","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="credit_check", timestamp="2025-10-20 12:00:00")), 3)
    #     # id = IWC_R2_S8_004, req = dequeue(), resp = {"provider":"credit_check","user_id":1}. # this was the bug
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     # id = IWC_R2_S8_005, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="credit_check"))
    #     # id = IWC_R2_S8_006, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))

    # def test__bank_statements_prioritisation__global(self):

    #     queue = Queue()

    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp='2025-10-20 12:00:00')), 1)
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp='2025-10-20 12:01:00')), 2)
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="companies_house", timestamp='2025-10-20 12:02:00')), 3)

    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="companies_house"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     self.assertIsNone(queue.dequeue())

    # def test__bank_statements_prioritisation__user(self):
    #     # user1 now has 3 tasks - bank_statements must go to end of THEIR list, but not ahead of user2's task

    #     queue = Queue()

    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp='2025-10-20 12:00:00')), 1)
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp='2025-10-20 12:01:00')), 2)
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp='2025-10-20 12:01:00')), 3)
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="companies_house", timestamp='2025-10-20 12:02:00')), 4)

    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="companies_house"))
    #     self.assertIsNone(queue.dequeue())

    # def test__age(self):

    #     queue = Queue()
    #     self.assertEqual(queue.age, 0)

    #     queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp='2025-10-20 12:00:00'))
    #     self.assertEqual(queue.age, 0)

    #     queue.enqueue(TaskSubmission(user_id=2, provider="id_verification", timestamp='2025-10-20 12:05:00'))
    #     self.assertEqual(queue.age, 300)

    #     queue.enqueue(TaskSubmission(user_id=3, provider="id_verification", timestamp='2025-10-20 12:06:00'))
    #     self.assertEqual(queue.age, 360)

    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     self.assertEqual(queue.age, 60)

    def test__bank_statements_age(self):

        queue = Queue()

        self.assertEqual(1, queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp='2025-10-20 12:00:00')))
        self.assertEqual(2, queue.enqueue(TaskSubmission(user_id=2, provider="bank_statements", timestamp='2025-10-20 12:01:00')))
        self.assertEqual(3, queue.enqueue(TaskSubmission(user_id=3, provider="companies_house", timestamp='2025-10-20 12:07:00')))

        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="bank_statements"))
        self.assertEqual(queue.dequeue(), TaskDispatch(user_id=3, provider="companies_house"))

    # def test__bank_statements_age2(self):

    #     queue = Queue()

    #     queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp='2025-10-20 12:00:00'))
    #     queue.enqueue(TaskSubmission(user_id=2, provider="bank_statements", timestamp='2025-10-20 12:02:00'))
    #     queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp='2025-10-20 12:02:00'))
    #     queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp='2025-10-20 12:03:00'))
    #     queue.enqueue(TaskSubmission(user_id=3, provider="companies_house", timestamp='2025-10-20 12:10:00'))

    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="bank_statements"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=3, provider="companies_house"))

        # I am beginning to lose my mind here...
        # I have already ruined my weekend by being up this late. It might as well count for something.
        # Let's eat a 10-minute penalty and get all the test-code we need. Then we're going to figure this out.

    # def test__R5(self):
    #     queue = Queue()

    #     # id = IWC_R5_S1_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S1_001, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S1_002, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S1_003, req = size(), resp = 1
    #     self.assertEqual(queue.size, 1)
    #     # id = IWC_R5_S1_004, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))

    #     # id = IWC_R5_S2_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S2_001, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S2_002, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:01:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:01:00")), 2)
    #     # id = IWC_R5_S2_003, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:06:00","user_id":6}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=6, provider="id_verification", timestamp="2025-10-20 12:06:00")), 3)
    #     # id = IWC_R5_S2_004, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     # id = IWC_R5_S2_005, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     # id = IWC_R5_S2_006, req = dequeue(), resp = {"provider":"id_verification","user_id":6}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=6, provider="id_verification"))

    #     # id = IWC_R5_S3_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S3_001, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S3_002, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:01:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:01:00")), 2)
    #     # id = IWC_R5_S3_003, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:06:00","user_id":1}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:06:00")), 3)
    #     # id = IWC_R5_S3_004, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     # id = IWC_R5_S3_005, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     # id = IWC_R5_S3_006, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))

    #     # id = IWC_R5_S4_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S4_001, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S4_002, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:01:00","user_id":2}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="bank_statements", timestamp="2025-10-20 12:01:00")), 2)
    #     # id = IWC_R5_S4_003, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:07:00","user_id":3}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=3, provider="companies_house", timestamp="2025-10-20 12:07:00")), 3)
    #     # id = IWC_R5_S4_004, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     # id = IWC_R5_S4_005, req = dequeue(), resp = {"provider":"bank_statements","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="bank_statements"))
    #     # id = IWC_R5_S4_006, req = dequeue(), resp = {"provider":"companies_house","user_id":3}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=3, provider="companies_house"))

    #     # id = IWC_R5_S5_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S5_001, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S5_002, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:00:00")), 2)
    #     # id = IWC_R5_S5_003, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:06:00","user_id":6}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=6, provider="id_verification", timestamp="2025-10-20 12:06:00")), 3)
    #     # id = IWC_R5_S5_004, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     # id = IWC_R5_S5_005, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     # id = IWC_R5_S5_006, req = dequeue(), resp = {"provider":"id_verification","user_id":6}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=6, provider="id_verification"))

    #     # id = IWC_R5_S6_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S6_001, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S6_002, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:01:00","user_id":2}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="companies_house", timestamp="2025-10-20 12:01:00")), 2)
    #     # id = IWC_R5_S6_003, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:06:00","user_id":2}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="id_verification", timestamp="2025-10-20 12:06:00")), 3)
    #     # id = IWC_R5_S6_004, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:07:00","user_id":2}), resp = 4
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="bank_statements", timestamp="2025-10-20 12:07:00")), 4)
    #     # id = IWC_R5_S6_005, req = dequeue(), resp = {"provider":"companies_house","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="companies_house"))
    #     # id = IWC_R5_S6_006, req = dequeue(), resp = {"provider":"id_verification","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="id_verification"))
    #     # id = IWC_R5_S6_007, req = dequeue(), resp = {"provider":"bank_statements","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="bank_statements"))
    #     # id = IWC_R5_S6_008, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))

    #     # id = IWC_R5_S7_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S7_001, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:00:00","user_id":2}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="companies_house", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S7_002, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:01:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:01:00")), 2)
    #     # id = IWC_R5_S7_003, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:02:00","user_id":2}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="id_verification", timestamp="2025-10-20 12:02:00")), 3)
    #     # id = IWC_R5_S7_004, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:07:00","user_id":2}), resp = 4
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="bank_statements", timestamp="2025-10-20 12:07:00")), 4)
    #     # id = IWC_R5_S7_005, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:08:00","user_id":1}), resp = 5
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:08:00")), 5)
    #     # id = IWC_R5_S7_006, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:09:00","user_id":1}), resp = 6
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:09:00")), 6)
    #     # id = IWC_R5_S7_007, req = dequeue(), resp = {"provider":"companies_house","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="companies_house"))
    #     # id = IWC_R5_S7_008, req = dequeue(), resp = {"provider":"id_verification","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="id_verification"))
    #     # id = IWC_R5_S7_009, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     # id = IWC_R5_S7_010, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     # id = IWC_R5_S7_011, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     # id = IWC_R5_S7_012, req = dequeue(), resp = {"provider":"bank_statements","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="bank_statements"))

    #     # id = IWC_R5_S8_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S8_001, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S8_002, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":2}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="bank_statements", timestamp="2025-10-20 12:00:00")), 2)
    #     # id = IWC_R5_S8_003, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:01:00","user_id":3}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=3, provider="companies_house", timestamp="2025-10-20 12:01:00")), 3)
    #     # id = IWC_R5_S8_004, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:07:00","user_id":3}), resp = 4
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=3, provider="id_verification", timestamp="2025-10-20 12:07:00")), 4)
    #     # id = IWC_R5_S8_005, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     # id = IWC_R5_S8_006, req = dequeue(), resp = {"provider":"bank_statements","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="bank_statements"))
    #     # id = IWC_R5_S8_007, req = dequeue(), resp = {"provider":"companies_house","user_id":3}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=3, provider="companies_house"))
    #     # id = IWC_R5_S8_008, req = dequeue(), resp = {"provider":"id_verification","user_id":3}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=3, provider="id_verification"))

    #     # id = IWC_R5_S9_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S9_001, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S9_002, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":2}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="bank_statements", timestamp="2025-10-20 12:00:00")), 2)
    #     # id = IWC_R5_S9_003, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:01:00","user_id":2}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="companies_house", timestamp="2025-10-20 12:01:00")), 3)
    #     # id = IWC_R5_S9_004, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:07:00","user_id":2}), resp = 4
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="id_verification", timestamp="2025-10-20 12:07:00")), 4)
    #     # id = IWC_R5_S9_005, req = dequeue(), resp = {"provider":"bank_statements","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="bank_statements"))
    #     # id = IWC_R5_S9_006, req = dequeue(), resp = {"provider":"companies_house","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="companies_house"))
    #     # id = IWC_R5_S9_007, req = dequeue(), resp = {"provider":"id_verification","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="id_verification"))
    #     # id = IWC_R5_S9_008, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))

    #     # id = IWC_R5_S10_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S10_001, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S10_002, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:01:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:01:00")), 2)
    #     # id = IWC_R5_S10_003, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:02:00","user_id":1}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:02:00")), 3)
    #     # id = IWC_R5_S10_004, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:03:00","user_id":2}), resp = 4
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="companies_house", timestamp="2025-10-20 12:03:00")), 4)
    #     # id = IWC_R5_S10_005, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     # id = IWC_R5_S10_006, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     # id = IWC_R5_S10_007, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     # id = IWC_R5_S10_008, req = dequeue(), resp = {"provider":"companies_house","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="companies_house"))

    #     # id = IWC_R5_S11_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S11_001, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:07:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:07:00")), 1)
    #     # id = IWC_R5_S11_002, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:01:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:01:00")), 2)
    #     # id = IWC_R5_S11_003, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:00:00","user_id":2}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="companies_house", timestamp="2025-10-20 12:00:00")), 3)
    #     # id = IWC_R5_S11_004, req = dequeue(), resp = {"provider":"companies_house","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="companies_house"))
    #     # id = IWC_R5_S11_005, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     # id = IWC_R5_S11_006, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))

    #     # id = IWC_R5_S12_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S12_001, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:07:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:07:00")), 1)
    #     # id = IWC_R5_S12_002, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:07:00","user_id":1}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:07:00")), 2)
    #     # id = IWC_R5_S12_003, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:01:00","user_id":1}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:01:00")), 3)
    #     # id = IWC_R5_S12_004, req = enqueue({"provider":"credit_check","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 4
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="credit_check", timestamp="2025-10-20 12:00:00")), 4)
    #     # id = IWC_R5_S12_005, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     # id = IWC_R5_S12_006, req = dequeue(), resp = {"provider":"credit_check","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="credit_check"))
    #     # id = IWC_R5_S12_007, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     # id = IWC_R5_S12_008, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))

    #     # id = IWC_R5_S13_000, req = purge(), resp = true
    #     self.assertTrue(queue.purge())
    #     # id = IWC_R5_S13_001, req = enqueue({"provider":"id_verification","timestamp":"2025-10-20 12:00:00","user_id":1}), resp = 1
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="id_verification", timestamp="2025-10-20 12:00:00")), 1)
    #     # id = IWC_R5_S13_002, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:02:00","user_id":2}), resp = 2
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=2, provider="bank_statements", timestamp="2025-10-20 12:02:00")), 2)
    #     # id = IWC_R5_S13_003, req = enqueue({"provider":"bank_statements","timestamp":"2025-10-20 12:02:00","user_id":1}), resp = 3
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="bank_statements", timestamp="2025-10-20 12:02:00")), 3)
    #     # id = IWC_R5_S13_004, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:03:00","user_id":1}), resp = 4
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=1, provider="companies_house", timestamp="2025-10-20 12:03:00")), 4)
    #     # id = IWC_R5_S13_005, req = enqueue({"provider":"companies_house","timestamp":"2025-10-20 12:10:00","user_id":3}), resp = 5
    #     self.assertEqual(queue.enqueue(TaskSubmission(user_id=3, provider="companies_house", timestamp="2025-10-20 12:10:00")), 5)
    #     # id = IWC_R5_S13_006, req = dequeue(), resp = {"provider":"id_verification","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="id_verification"))
    #     # id = IWC_R5_S13_007, req = dequeue(), resp = {"provider":"bank_statements","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="bank_statements"))
    #     # id = IWC_R5_S13_008, req = dequeue(), resp = {"provider":"companies_house","user_id":1}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=1, provider="companies_house"))
    #     # id = IWC_R5_S13_009, req = dequeue(), resp = {"provider":"bank_statements","user_id":2}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=2, provider="bank_statements"))
    #     # id = IWC_R5_S13_010, req = dequeue(), resp = {"provider":"companies_house","user_id":3}
    #     self.assertEqual(queue.dequeue(), TaskDispatch(user_id=3, provider="companies_house"))


# Result is: FAILED
# Some requests have failed (18/109). Here are some of them:

# Test: IWC_R5_S5_004 | Method: dequeue | Params: []
# Assertion: equals
# Expected: {"provider":"bank_statements","user_id":1}
# Actual:   {"provider":"companies_house","user_id":1}

# ----------------------------------------

# Test: IWC_R5_S5_005 | Method: dequeue | Params: []
# Assertion: equals
# Expected: {"provider":"companies_house","user_id":1}
# Actual:   {"provider":"bank_statements","user_id":1}

# ----------------------------------------

# Test: IWC_R5_S6_005 | Method: dequeue | Params: []
# Assertion: equals
# Expected: {"provider":"bank_statements","user_id":1}
# Actual:   {"provider":"companies_house","user_id":2}

# ----------------------------------------

if __name__ == "__main__":
    unittest.main()


