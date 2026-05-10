import logging
from dataclasses import dataclass
from datetime import datetime
from enum import IntEnum

# LEGACY CODE ASSET
# RESOLVED on deploy
from solutions.IWC.task_types import TaskSubmission, TaskDispatch


logger = logging.getLogger(__name__)


def raise_internal_notification(message):
    logger.error(f"Internal notification: {message}")
    # send an email / Slack / OpsGenie in here


class Priority(IntEnum):
    """Represents the queue ordering tiers observed in the legacy system."""
    HIGH = 1
    NORMAL = 2

@dataclass
class Provider:
    name: str
    base_url: str
    depends_on: list[str]

# MAX_TIMESTAMP = datetime.max.replace(tzinfo=None)
MAX_TIMESTAMP = '9999-12-31 23:59:59'

COMPANIES_HOUSE_PROVIDER = Provider(
    name="companies_house", base_url="https://fake.companieshouse.co.uk", depends_on=[]
)


CREDIT_CHECK_PROVIDER = Provider(
    name="credit_check",
    base_url="https://fake.creditcheck.co.uk",
    depends_on=["companies_house"],
)


BANK_STATEMENTS_PROVIDER = Provider(
    name="bank_statements", base_url="https://fake.bankstatements.co.uk", depends_on=[]
)

ID_VERIFICATION_PROVIDER = Provider(
    name="id_verification", base_url="https://fake.idv.co.uk", depends_on=[]
)


REGISTERED_PROVIDERS: list[Provider] = [
    BANK_STATEMENTS_PROVIDER,
    COMPANIES_HOUSE_PROVIDER,
    CREDIT_CHECK_PROVIDER,
    ID_VERIFICATION_PROVIDER,
]

class Queue:
    def __init__(self):
        self._queue = []

        self._task_hashes = set()
        self._min_task_timestamp = None
        self._max_task_timestamp = None
        self._insertion_order = 0

    def _collect_dependencies(self, task: TaskSubmission) -> list[TaskSubmission]:
        provider = next((p for p in REGISTERED_PROVIDERS if p.name == task.provider), None)
        if provider is None:
            return []

        tasks: list[TaskSubmission] = []
        for dependency in provider.depends_on:
            dependency_task = TaskSubmission(
                provider=dependency,
                user_id=task.user_id,
                timestamp=task.timestamp,
            )
            tasks.extend(self._collect_dependencies(dependency_task))
            tasks.append(dependency_task)
        return tasks

    @staticmethod
    def _priority_for_task(task):
        metadata = task.metadata
        raw_priority = metadata.get("priority", Priority.NORMAL)
        try:
            return Priority(raw_priority)
        except (TypeError, ValueError):
            return Priority.NORMAL

    @staticmethod
    def _earliest_group_timestamp_for_task(task):
        metadata = task.metadata
        return metadata.get("group_earliest_timestamp", MAX_TIMESTAMP)

    @staticmethod
    def _timestamp_for_task(task):
        timestamp = task.timestamp
        if isinstance(timestamp, datetime):
            return timestamp.replace(tzinfo=None)
        if isinstance(timestamp, str):
            return datetime.fromisoformat(timestamp).replace(tzinfo=None)
        return timestamp

    def _already_enqueued(self, task: TaskSubmission) -> bool:
        task_hash = task.hash_value()
        return task_hash in self._task_hashes
    
    def _is_old_bank_statement_task(self, task: TaskSubmission) -> bool:
        # if the bank statement task is older than 5 mins, then we treat it like any other task
        # if the bank statement task is not yet 5 mins old, it is sent to end of queue
        if self._is_bank_statement_task(task):
            if (
                self._max_task_timestamp is not None
                and (self._max_task_timestamp - self._timestamp_for_task(task)).total_seconds() >= 300
            ):
                # Note: this is not good for ordering, may need a wrapper for that
                return True            
        return False
    
    def _sort_old_bank_statement_task(self, task: TaskSubmission) -> int:
        return 1 - int(self._is_old_bank_statement_task(task))

    @staticmethod    
    def _is_bank_statement_task(task: TaskSubmission) -> bool:
        return task.provider == "bank_statements"
    
    def _sort_insertion_order(self, task: TaskSubmission) -> int:
        return task.metadata.get("i", 999_999)

    def _update_timestamps(self, task: TaskSubmission):
        timestamp_for_task = self._timestamp_for_task(task)

        if self._min_task_timestamp is None:
            self._min_task_timestamp = timestamp_for_task
        elif timestamp_for_task < self._min_task_timestamp:
            self._min_task_timestamp = timestamp_for_task

        if self._max_task_timestamp is None:
            self._max_task_timestamp = timestamp_for_task
        elif timestamp_for_task > self._max_task_timestamp:
            self._max_task_timestamp = timestamp_for_task
    
    def _get_min_max_timestamps_from_queue(self):
        # This is O(N) so use sparingly
        self._min_task_timestamp = None
        self._max_task_timestamp = None
        if not self._queue:
            return

        for task in self._queue:
            self._update_timestamps(task)

    def enqueue(self, item: TaskSubmission) -> int:
        if self._already_enqueued(item):
            return self.size

        tasks = [*self._collect_dependencies(item), item]

        for task in tasks:

            # I need to check on BOTH main task AND its deps.
            if self._already_enqueued(task):

                # search the queue for this task - use the earliest timestamp
                task_hash = task.hash_value()
                for existing_task in self._queue:
                    if existing_task.hash_value() == task_hash:
                        existing_timestamp = self._timestamp_for_task(existing_task)
                        new_timestamp = self._timestamp_for_task(task)
                        if new_timestamp < existing_timestamp:
                            existing_task.timestamp = task.timestamp
                            self._update_timestamps(existing_task)

                        break

                continue
            else:
                self._task_hashes.add(task.hash_value())
                self._update_timestamps(task)
                
            metadata = task.metadata
            metadata.setdefault("priority", Priority.NORMAL)
            metadata.setdefault("group_earliest_timestamp", MAX_TIMESTAMP)

            self._insertion_order += 1
            metadata['i'] = self._insertion_order
            self._queue.append(task)

        return self.size

    def dequeue(self):
        # dequeue is already an O(N) operation, so performance isn't imperative here

        if self.size == 0:
            return None

        user_ids = {task.user_id for task in self._queue}
        task_count = {}
        priority_timestamps = {}
        for user_id in user_ids:
            user_tasks = [t for t in self._queue if t.user_id == user_id]
            earliest_timestamp = sorted(user_tasks, key=lambda t: t.timestamp)[0].timestamp
            priority_timestamps[user_id] = earliest_timestamp
            task_count[user_id] = len(user_tasks)

        for task in self._queue:
            metadata = task.metadata
            current_earliest = metadata.get("group_earliest_timestamp", MAX_TIMESTAMP)
            raw_priority = metadata.get("priority")
            try:
                priority_level = Priority(raw_priority)
            except (TypeError, ValueError):
                priority_level = None

            if priority_level is None or priority_level == Priority.NORMAL:
                metadata["group_earliest_timestamp"] = MAX_TIMESTAMP
                if task_count[task.user_id] >= 3:
                    metadata["group_earliest_timestamp"] = priority_timestamps[task.user_id]
                    metadata["priority"] = Priority.HIGH
                elif self._is_old_bank_statement_task(task):
                    metadata["group_earliest_timestamp"] = priority_timestamps[task.user_id]
                    metadata["priority"] = Priority.HIGH
                else:
                    metadata["priority"] = Priority.NORMAL
            else:
                metadata["group_earliest_timestamp"] = current_earliest
                metadata["priority"] = priority_level

        # "before the queue is ordered", check if there is a bnk statements task to be prioritised
        # but some tasks still take priority over

        print('-----     1     -----')
        for task in self._queue:
            print(task)

        print('-----     1.5     -----')
        for task in self._queue:
            print((
                self._priority_for_task(task),
                self._sort_old_bank_statement_task(task),
                self._is_bank_statement_task(task),
                self._earliest_group_timestamp_for_task(task),
                self._timestamp_for_task(task),
            ))

        self._queue.sort(
            key=lambda i: (
                self._priority_for_task(i),
                self._timestamp_for_task(i),
                self._sort_old_bank_statement_task(i),
                self._sort_insertion_order(i),
                self._is_bank_statement_task(i),
                self._earliest_group_timestamp_for_task(i),
            )
        )

        print('-----     2     -----')
        for task in self._queue:
            print(task)

        print('-----     2.5     -----')
        for task in self._queue:
            print((
                self._priority_for_task(task),
                self._is_old_bank_statement_task(task),
                self._is_bank_statement_task(task),
                self._earliest_group_timestamp_for_task(task),
                self._timestamp_for_task(task),
            ))

        task = self._queue.pop(0)

        print('-----     3     -----')
        print(task)

        # remove from de-duplication set
        task_hash = task.hash_value()

        # should we raise an error if not found...
        # If I cannot dequeue a task, then I cannot re-enqueue it later, so it becomes impossible to retry
        # proposed solution: make the problem visible but don't crash the system as we have other work to do
        try:
            self._task_hashes.remove(task_hash)
        except KeyError:
            raise_internal_notification(f"Task hash {task_hash} not found in de-duplication set")
        
        task_timestamp = self._timestamp_for_task(task)
        if task_timestamp == self._min_task_timestamp or task_timestamp == self._max_task_timestamp:
            self._get_min_max_timestamps_from_queue()

        return TaskDispatch(
            provider=task.provider,
            user_id=task.user_id,
        )

    @property
    def size(self):
        return len(self._queue)

    @property
    def age(self) -> int:
        if self._min_task_timestamp is None or self._max_task_timestamp is None:
            return 0
    
        # oh man, 10min penalty because of int / float conversion...
        return int((self._max_task_timestamp - self._min_task_timestamp).total_seconds())

    def purge(self):
        self._queue.clear()
        self._task_hashes.clear()
        return True

"""
===================================================================================================

The following code is only to visualise the final usecase.
No changes are needed past this point.

To test the correct behaviour of the queue system, import the `Queue` class directly in your tests.

===================================================================================================

```python
import asyncio
import logging
from fastapi import FastAPI
from contextlib import asynccontextmanager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(queue_worker())
    yield
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        logger.info("Queue worker cancelled on shutdown.")


app = FastAPI(lifespan=lifespan)
queue = Queue()


@app.get("/")
def read_root():
    return {
        "registered_providers": [
            {"name": p.name, "base_url": p.base_url} for p in registered_providers
        ]
    }


class DataRequest(BaseModel):
    user_id: int
    providers: list[str]


@app.post("/fetch_customer_data")
def fetch_customer_data(data: DataRequest):
    provider_names = [p.name for p in registered_providers]

    for provider in data.providers:
        if provider not in provider_names:
            logger.warning(f"Provider {provider} doesn't exists. Skipping")
            continue

        queue.enqueue(
            TaskSubmission(
                provider=provider,
                user_id=data.user_id,
                timestamp=datetime.now(),
            )
        )

    return {"status": f"{len(data.providers)} Task(s) added to queue"}


async def queue_worker():
    while True:
        if queue.size == 0:
            await asyncio.sleep(1)
            continue

        task = queue.dequeue()
        if not task:
            continue

        logger.info(f"Processing task: {task}")
        await asyncio.sleep(2)
        logger.info(f"Finished task: {task}")
```
"""






