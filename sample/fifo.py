"""A small FIFO for cooperative jobs on one asyncio event loop."""

import asyncio
from collections import deque
from collections.abc import Awaitable, Callable


class BoundedFIFO:
    """Limit active and waiting jobs separately. FIFO governs admission."""

    def __init__(self, concurrency: int, backlog: int) -> None:
        if type(concurrency) is not int or type(backlog) is not int:
            raise TypeError("Queue limits must be integers")
        if concurrency < 1 or backlog < 0:
            raise ValueError("Require concurrency >= 1 and backlog >= 0")
        self._free = concurrency
        self._backlog = backlog
        self._waiting: deque[asyncio.Event] = deque()

    async def run[T](self, job: Callable[[], Awaitable[T]]) -> T:
        """Call the job factory only after admission. Reject overflow immediately."""
        if self._free:
            self._free -= 1
        else:
            if len(self._waiting) >= self._backlog:
                raise asyncio.QueueFull

            turn = asyncio.Event()
            self._waiting.append(turn)
            try:
                await turn.wait()
            except asyncio.CancelledError:
                if turn.is_set():
                    # A slot was reserved for us just before cancellation.
                    self._release()
                else:
                    self._waiting.remove(turn)
                raise

        try:
            return await job()
        finally:
            self._release()

    def _release(self) -> None:
        if self._waiting:
            # Hand the slot directly to the oldest waiter so arrivals cannot cut in.
            self._waiting.popleft().set()
        else:
            self._free += 1


async def demo() -> None:
    queue = BoundedFIFO(concurrency=2, backlog=3)

    async def mock_job(label: str) -> str:
        print(f"Starting {label}")
        await asyncio.sleep(0.01)
        print(f"Finished {label}")
        return label

    async def submit(label: str) -> str:
        return await queue.run(lambda: mock_job(label))

    completed = await asyncio.gather(*(submit(label) for label in "ABCDE"))
    print("Completed", len(completed), "mock jobs")


if __name__ == "__main__":
    asyncio.run(demo())
